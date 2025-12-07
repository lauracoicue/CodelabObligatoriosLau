import sounddevice as sd
from scipy.io.wavfile import write
import speech_recognition as sr
import tempfile, os
import webbrowser
from datetime import datetime
import random
import unicodedata
import urllib.parse
import os


SRATE = 16000     # tasa de muestreo
DUR = 5           # segundos

print("Grabando... habla ahora!")
audio = sd.rec(int(DUR*SRATE), samplerate=SRATE, channels=1, dtype='int16')
sd.wait()
print("Listo, procesando...")

# guarda a WAV temporal
tmp_wav = tempfile.mktemp(suffix=".wav")
write(tmp_wav, SRATE, audio)

# reconoce con SpeechRecognition
r = sr.Recognizer()
with sr.AudioFile(tmp_wav) as source:
    data = r.record(source)


def subir_volumen():
    os.system("pactl set-sink-volume @DEFAULT_SINK@ +5%")
    print("🔊 Volumen subido +5%")

def bajar_volumen():
    os.system("pactl set-sink-volume @DEFAULT_SINK@ -5%")
    print("🔉 Volumen bajado -5%")

def limpiar_texto(texto):
    # pasamos a minúsculas
    texto = texto.lower()
    # quitamos tildes
    texto = ''.join(
        c for c in unicodedata.normalize('NFD', texto)
        if unicodedata.category(c) != 'Mn'
    )
    return texto

try:
    texto = r.recognize_google(data, language="es-ES")
    print("Dijiste:", texto)

    cmd = texto.lower()

    if "hola" in cmd:
        print("¡Hola, bienvenido al curso!")

    #Clima

    elif "clima" in cmd:
        webbrowser.open("https://wttr.in/bogota?format=3")
        print("El clima es")
    #Traductor 

    elif "abrir traductor" in cmd:
        webbrowser.open("https://translate.google.com/?hl=es&sl=auto&tl=es&op=translate")
    
    #Youtube

    elif "abrir youtube" in cmd:
        webbrowser.open("https://www.youtube.com")

    
    #FUNCIONES NUEVAS
    elif "musica" in cmd or "cancion" in cmd:
        # limpiamos acentos y minúsculas
        query = limpiar_texto(cmd)

        # quitamos palabras clave comunes
        for palabra in ["colocame", "pon", "musica", "cancion", "canciones", "de"]:
            query = query.replace(palabra, "")

        query = query.strip()

        # valor por defecto
        if query == "":
            query = "pop"
        
        url = f"https://www.youtube.com/results?search_query={query}"
        webbrowser.open(url)
        print(f"Reproduciendo en YouTube: {query}")

    #FUNCIONES NUEVAS

    elif "traducir" in cmd:
        # quitamos la palabra clave "traducir"
        frase = cmd.replace("traducir", "").strip()

        if frase == "":
            frase = "hello"  # valor por defecto si no dices nada

        # codificamos la frase para la URL
        frase_url = urllib.parse.quote(frase)

        url = f"https://translate.google.com/?sl=auto&tl=es&text={frase_url}&op=translate"
        webbrowser.open(url)
        print(f"🔤 Traduciendo: {frase}")

    elif "sube el volumen" in cmd or "subir volumen" in cmd:
        subir_volumen()

    elif "baja el volumen" in cmd or "bajar volumen" in cmd:
        bajar_volumen()

    
    elif "abrir chistes" in cmd:
        chistes = [
            "¿Cuál es el animal más antiguo? La cebra, porque está en blanco y negro"
            "¿Qué le dice una impresora a otra? Esa hoja es tuya o es una impresión mía"
        ]
        print("Primer chiste", random.choise(chistes))

    else:
        print("Comando no reconocido.")

except sr.UnknownValueError:
    print("No se entendió el audio.")
except sr.RequestError as e:
    print("Error:", e)
finally:
    if os.path.exists(tmp_wav):
        os.remove(tmp_wav)