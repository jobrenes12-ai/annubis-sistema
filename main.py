import speech_recognition as sr
import os
from annubis_brain import procesar_orden_annubis

def iniciar_escucha_jarvis():
    recognizer = sr.Recognizer()
    mic = sr.Microphone()
    
    # Configuramos el umbral de energía manual para ignorar murmullos lejanos
    recognizer.dynamic_energy_threshold = False
    recognizer.energy_threshold = 300  
    
    with mic as source:
        print("\n🎙️  [Jarvis] Calibrando el ruido de fondo de la habitación... Un segundo.")
        recognizer.adjust_for_ambient_noise(source, duration=2)
        print("🟢 [Jarvis] Sistemas en línea, Señor. Escuchando únicamente comandos directos...\n")
        
        while True:
            try:
                # Escuchamos el fragmento de voz ambiente
                audio = recognizer.listen(source, phrase_time_limit=5)
                
                # Traducimos a texto en español de Costa Rica
                texto_escuchado = recognizer.recognize_google(audio, language="es-CR").strip().lower()
                
                # REGLA ESTRICTA: El comando debe empezar con "jarvis"
                if texto_escuchado.startswith("jarvis"):
                    # Extraemos la orden quitando la palabra clave del inicio
                    orden = texto_escuchado.replace("jarvis", "", 1).strip()
                    
                    if orden:
                        print(f"🚀 Comando válido detectado: '{orden}'")
                        procesar_orden_annubis(orden)
                    else:
                        print("🤖 Jarvis: ¿Sí, Señor? Estoy a su disposición.")
                        procesar_orden_annubis("Diga: ¿Sí Señor, en qué le puedo colaborar?")
                        
            except sr.UnknownValueError:
                # Si escucha un ruido borroso o no entiende palabras, pasa de largo en absoluto silencio
                pass
                
            except sr.RequestError as e:
                print(f"❌ Error en el motor de voz: {e}")
                break

if __name__ == "__main__":
    iniciar_escucha_jarvis()