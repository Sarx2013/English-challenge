import sounddevice as sd
import numpy as np
import speech_recognition as sr
from googletrans import Translator
import random

palabras = {
    "facil": ["gato", "perro", "manzana", "leche", "sol"],
    "medio": ["banano", "escuela", "amigo", "ventana", "amarillo"],
    "dificil": ["tecnologia", "universidad", "informacion", "pronunciacion", "imaginacion"]
}
translator = Translator()
recognizer = sr.Recognizer()
niveles = ["facil", "medio", "dificil"]

def grabar_voz():
    print("🎤 ¡DILA EN INGLES!")
    partes, hablando, silencio = [], False, 0
    with sd.InputStream(samplerate=16000, channels=1, dtype="int16") as stream:
        while True:
            audio, _ = stream.read(1024)
            volumen = np.abs(audio.astype(np.float32)).mean()
            if volumen > 500:
                hablando, silencio = True, 0
            elif hablando:
                silencio += 1
            if hablando:
                partes.append(audio.copy())
            if hablando and silencio > 20:
                break
    return sr.AudioData(np.concatenate(partes).tobytes(), 16000, 2)

print("🎮 ¡BIENVENIDO AL JUEGO!")

while True:
    puntos, errores = 0, 0

    while errores < 3:
        opcion = input("\nElige nivel: 1. Fácil  2. Medio  3. Difícil: ")
        if opcion not in ["1", "2", "3"]:
            print("❌ Opción no válida.")
            continue

        nivel = niveles[int(opcion) - 1]
        print("\n🔥 NIVEL:", nivel.upper())
        lista = palabras[nivel].copy()
        random.shuffle(lista)

        for palabra in lista:
            if errores >= 3:
                break
            print("\n🇪🇸 Pronuncia en inglés:", palabra)
            traduccion = "No disponible"
            try:
                traduccion = translator.translate(palabra, src="es", dest="en").text.lower().strip()
                respuesta = recognizer.recognize_google(grabar_voz(), language="en-US").lower().strip()
                print("🗣️ Dijiste:", respuesta, "| 🇬🇧 Correcto:", traduccion)
                if respuesta == traduccion:
                    puntos += 1
                    print("✅ ¡Correcto! +1 punto")
                else:
                    errores += 1
                    print("❌ Incorrecto.")
            except sr.UnknownValueError:
                errores += 1
                print("❌ No pude entenderte. Correcto:", traduccion)
            except sr.RequestError:
                print("❌ Error de conexión.")
            except Exception as e:
                print("❌ Error:", e)
            print("⭐ Puntos:", puntos, "| ❌ Errores:", errores, "/ 3")

        if errores < 3:
            print("\n🏆 ¡Terminaste el nivel", nivel.upper() + "!")

    print("\n🎮 FIN DEL JUEGO | ⭐ Puntos:", puntos, "| ❌ Errores:", errores)
    if input("¿Jugar otra vez? (si/no): ").lower() != "si":
        print("🏆 ¡Gracias por jugar!")
        break
