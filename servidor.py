from fastapi import FastAPI, UploadFile, File, Form
import librosa
import numpy as np
import shutil
import os

# 1. Creamos la aplicación servidora
app = FastAPI(title="Klonlash API Coach")

# Diccionario con las rutas de los audios maestros (¡Ajusta los nombres según tus archivos!)
AUDIOS_MAESTROS = {
    "lama": "Audios/Analisis_manolo.mp3",
    "vini": "Audios/Defensa_vini_mbapies.mp3",
    "cristiano": "Audios/Cristiano_Comiditas_fuera.mp3",
    "mbappe": "Audios/MBAPPE_[pitos].mp3"
}

# --- TU FUNCIÓN DE ANÁLISIS (Intacta) ---
def analizar_voz(ruta_del_audio):
    y, sr = librosa.load(ruta_del_audio, sr=None, duration=10)
    
    # Tono
    f0 = librosa.yin(y, fmin=50, fmax=500)
    tono_medio = round(np.mean(f0[f0 > 0]), 2)
    
    # Ritmo
    tempo, _ = librosa.beat.beat_track(y=y, sr=sr)
    ritmo_bpm = round(float(tempo[0] if isinstance(tempo, np.ndarray) else tempo), 2)
    
    # Energía
    rms = librosa.feature.rms(y=y)
    energia_media = round(np.mean(rms) * 100, 2)
    
    return tono_medio, ritmo_bpm, energia_media


# --- 2. EL ENDPOINT (La puerta que escucha al móvil) ---
@app.post("/evaluar")
async def evaluar_imitacion(personaje: str = Form(...), audio_usuario: UploadFile = File(...)):
    """
    Esta función recibe el nombre del personaje que quieres imitar
    y el archivo de audio grabado desde el móvil.
    """
    # Verificamos que el personaje existe en nuestra base de datos
    if personaje not in AUDIOS_MAESTROS:
        return {"error": "Personaje no encontrado"}

    # Guardamos el audio que envía el usuario temporalmente para poder analizarlo
    ruta_temporal = f"temp_{audio_usuario.filename}"
    with open(ruta_temporal, "wb") as buffer:
        shutil.copyfileobj(audio_usuario.file, buffer)

    try:
        # 1. Analizamos la voz del famoso
        tono_fam, ritmo_fam, energia_fam = analizar_voz(AUDIOS_MAESTROS[personaje])
        
        # 2. Analizamos tu voz (el archivo temporal)
        tono_usu, ritmo_usu, energia_usu = analizar_voz(ruta_temporal)
        
        # 3. Calculamos el feedback (ahora lo guardamos en variables en lugar de hacer print)
        feedback_tono = "✅ TONO: ¡Clavado!"
        diff_tono = tono_usu - tono_fam
        if diff_tono > 15: feedback_tono = f"📉 TONO: Muy agudo. Bájsalo unos {abs(round(diff_tono))} Hz."
        elif diff_tono < -15: feedback_tono = f"📈 TONO: Muy grave. Súbelo unos {abs(round(diff_tono))} Hz."

        feedback_ritmo = "✅ RITMO: ¡Perfecto!"
        diff_ritmo = ritmo_usu - ritmo_fam
        if diff_ritmo > 10: feedback_ritmo = "🐢 RITMO: Vas acelerado. Frena un poco."
        elif diff_ritmo < -10: feedback_ritmo = "🐇 RITMO: Vas muy lento. Más fluidez."

        feedback_energia = "✅ ENERGÍA: ¡Intensidad exacta!"
        diff_energia = energia_usu - energia_fam
        if diff_energia > 2: feedback_energia = "🤫 ENERGÍA: ¡Te has pasado! Relaja el volumen."
        elif diff_energia < -2: feedback_energia = "🔥 ENERGÍA: Te falta garra. Métele más aire."

        # 4. Empaquetamos todo en un JSON para enviarlo de vuelta al móvil
        respuesta = {
            "estado": "exito",
            "datos_usuario": {"tono": tono_usu, "ritmo": ritmo_usu, "energia": energia_usu},
            "consejos": {
                "tono": feedback_tono,
                "ritmo": feedback_ritmo,
                "energia": feedback_energia
            }
        }
        return respuesta

    finally:
        # Limpiamos borrando el archivo temporal para no llenar el disco duro
        if os.path.exists(ruta_temporal):
            os.remove(ruta_temporal)