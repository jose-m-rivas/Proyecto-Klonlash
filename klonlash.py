import librosa
import numpy as np

def extraer_tono_medio(ruta_del_audio):
    print(f"1. Buscando el audio en: {ruta_del_audio}...")
    
    # Añadimos 'duration=10' para que solo lea los primeros 10 segundos. 
    # Así evitamos que se quede colgado si el podcast o clip es muy largo.
    print("2. Cargando y decodificando el MP3 (esto puede tardar unos segundos)...")
    y, sr = librosa.load(ruta_del_audio, sr=None, duration=10)
    
    print("3. Archivo cargado. Calculando el tono (la parte matemática pesada)...")
    f0 = librosa.yin(y, fmin=50, fmax=500)
    
    print("4. Tono calculado. Limpiando silencios...")
    f0_voz_real = f0[f0 > 0]
    
    tono_medio = np.mean(f0_voz_real)
    tono_medio_redondeado = round(tono_medio, 2)
    
    print("¡Proceso terminado con éxito!")
    return tono_medio_redondeado


import librosa
import numpy as np

def analizar_voz(ruta_del_audio):
    print(f"\nAnalizando: {ruta_del_audio}...")
    
    # 1. Cargar el audio (limitado a 10 segundos para que sea rápido)
    y, sr = librosa.load(ruta_del_audio, sr=None, duration=10)
    
    # --- DATO 1: EL TONO (Pitch - Hz) ---
    f0 = librosa.yin(y, fmin=50, fmax=500)
    f0_voz_real = f0[f0 > 0]
    tono_medio = round(np.mean(f0_voz_real), 2)
    
    # --- DATO 2: EL RITMO (Tempo - BPM) ---
    # librosa.beat.beat_track detecta los "golpes" de voz como si fuera música
    # Nos devuelve los BPM (Beats Per Minute / Golpes por minuto)
    tempo, _ = librosa.beat.beat_track(y=y, sr=sr)
    # A veces librosa devuelve un array, así que nos aseguramos de sacar solo el número
    ritmo_bpm = round(float(tempo[0] if isinstance(tempo, np.ndarray) else tempo), 2)
    
    # --- DATO 3: LA ENERGÍA (Volumen - RMS) ---
    # RMS mide la fuerza de la onda de sonido. Nos dará un número pequeñito (ej. 0.05)
    # Lo multiplicamos por 100 para que sea más fácil de leer (ej. 5.0)
    rms = librosa.feature.rms(y=y)
    energia_media = round(np.mean(rms) * 100, 2)
    
    print("¡Análisis completado!")
    return tono_medio, ritmo_bpm, energia_media


def coach_de_imitacion(ruta_famoso, ruta_usuario):
    print("\n" + "="*40)
    print("🎙️ INICIANDO SESIÓN DE COACHING 🎙️")
    print("="*40)
    
    # 1. Analizamos ambas voces usando tu función anterior
    print("\n1. Escuchando al famoso...")
    tono_fam, ritmo_fam, energia_fam = analizar_voz(ruta_famoso)
    
    print("\n2. Escuchando tu imitación...")
    tono_usu, ritmo_usu, energia_usu = analizar_voz(ruta_usuario)
    
    print("\n--- 📝 EL VEREDICTO DEL COACH ---")
    
    # --- FEEDBACK DEL TONO ---
    # Calculamos la diferencia. Le damos un margen de 15 Hz de tolerancia.
    diff_tono = tono_usu - tono_fam
    if diff_tono > 15:
        print(f"📉 TONO: Estás {abs(round(diff_tono))} Hz por encima. Tu voz suena muy aguda, intenta hacerla más grave y profunda.")
    elif diff_tono < -15:
        print(f"📈 TONO: Estás {abs(round(diff_tono))} Hz por debajo. Tu voz suena muy grave, intenta hacerla más aguda.")
    else:
        print("✅ TONO: ¡Clavado! Tienes el mismo timbre base.")

    # --- FEEDBACK DEL RITMO ---
    # Margen de 10 BPM de tolerancia.
    diff_ritmo = ritmo_usu - ritmo_fam
    if diff_ritmo > 10:
        print("🐢 RITMO: Vas demasiado acelerado. Frena un poco y marca mejor las pausas.")
    elif diff_ritmo < -10:
        print("🐇 RITMO: Vas muy lento. Tienes que hablar con más fluidez y rapidez.")
    else:
        print("✅ RITMO: ¡Perfecto! Lleváis la misma velocidad.")

    # --- FEEDBACK DE ENERGÍA ---
    # Margen de 2 puntos de energía.
    diff_energia = energia_usu - energia_fam
    if diff_energia > 2:
        print("🤫 ENERGÍA: ¡Te has pasado de fuerza! Relaja un poco el volumen, estás gritando más que él.")
    elif diff_energia < -2:
        print("🔥 ENERGÍA: Te falta garra. Métele más aire y volumen a la frase, ¡échale ganas!")
    else:
        print("✅ ENERGÍA: ¡Intensidad exacta!")
        
    print("\n" + "="*40)


# --- ZONA DE PRUEBAS ---
# Para probarlo, vamos a hacer trampa: compara dos audios de Lama distintos
# para ver cómo el "Coach" te corrige si usas el audio equivocado.

coach_de_imitacion("Audios/Analisis_manolo.mp3", "Audios/jose_manolo.mp3")

# --- ZONA DE PRUEBAS ---
#
# Analizamos a Manolo Lama tranquilo
#tono_lama, ritmo_lama, energia_lama = analizar_voz("Audios/Analisis_manolo.mp3")
#print(f"📊 RESULTADOS LAMA (Tranquilo):")
#print(f"   - Tono: {tono_lama} Hz")
#print(f"   - Ritmo: {ritmo_lama} BPM")
#print(f"   - Energía: {energia_lama} pts")

#tono_lama_gol, ritmo_lama_gol, energia_lama_gol = analizar_voz("Audios/Chilena_Manolo.mp3")
#print(f"\n📊 RESULTADOS LAMA (Gol):")
#print(f"   - Tono: {tono_lama_gol} Hz")
#print(f"   - Ritmo: {ritmo_lama_gol} BPM")
#print(f"   - Energía: {energia_lama_gol} pts")

#tono_vinicius, ritmo_vinicius, energia_vinicius = analizar_voz("Audios/Vinicius_ Mi debuti en Mundial_.mp3")
#print(f"\n📊 RESULTADOS VINICIUS:")
#print(f"   - Tono: {tono_vinicius} Hz")
#print(f"   - Ritmo: {ritmo_vinicius} BPM")
#print(f"   - Energía: {energia_vinicius} pts")

#tono_mbappe, ritmo_mbappe, energia_mbappe = analizar_voz("Audios/Defensa_vini_mbapies.mp3")
#print(f"\n📊 RESULTADOS MBAPPE:")
#print(f"   - Tono: {tono_mbappe} Hz")
#print(f"   - Ritmo: {ritmo_mbappe} BPM")
#print(f"   - Energía: {energia_mbappe} pts")

#tono_cr7, ritmo_cr7, energia_cr7 = analizar_voz("Audios/mencanta _el_7_bicho.mp3")
#print(f"\n📊 RESULTADOS CR7:")
#print(f"   - Tono: {tono_cr7} Hz")
#print(f"   - Ritmo: {ritmo_cr7} BPM")
#print(f"   - Energía: {energia_cr7} pts")