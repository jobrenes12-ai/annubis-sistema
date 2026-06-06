import os
from dotenv import load_dotenv
from openai import OpenAI
from elevenlabs.client import ElevenLabs
from elevenlabs import play

# Cargar las llaves secretas del archivo .env
load_dotenv()

# Inicializar los clientes de las APIs
openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
eleven_client = ElevenLabs(api_key=os.getenv("ELEVENLABS_API_KEY"))
VOICE_ID = os.getenv("ELEVENLABS_VOICE_ID")

def procesar_orden_annubis(orden_texto):
    """
    Recibe el texto del micrófono, le pregunta a OpenAI y genera el audio con ElevenLabs.
    """
    print(f"🧠 Annubis está procesando la orden: '{orden_texto}'")
    
    # 1. Configurar la personalidad de Annubis mediante el System Prompt
    system_instruction = (
        "Eres Annubis, un asistente de inteligencia artificial ultra avanzado, sofisticado y eficiente, "
        "inspirado en Jarvis de Iron Man. Respondes con elegancia, ingenio y siempre te diriges al usuario "
        "como 'Señor'. Tus respuestas deben ser concisas, directas y altamente profesionales, "
        "adecuadas para un entorno de desarrollo tecnológico y control de sistemas."
    )
    
    try:
        # 2. Enviar el texto a OpenAI (GPT-4o) para generar la respuesta manuscrita
        response = openai_client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_instruction},
                {"role": "user", "content": orden_texto}
            ],
            max_tokens=150,
            temperature=0.7
        )
        
        respuesta_texto = response.choices[0].message.content
        print(f"🤖 Respuesta de Annubis (Texto): {respuesta_texto}")
        
        # 3. Enviar la respuesta de texto a ElevenLabs para generar la voz de IA
        print("🔊 Generando respuesta de voz con ElevenLabs...")
        audio_stream = eleven_client.generate(
            text=respuesta_texto,
            voice=VOICE_ID,
            model="eleven_multilingual_v2"
        )
        
        # 4. Reproducir el audio directamente en los parlantes de tu Acer Nitro
        print("🎵 Reproduciendo audio...")
        play(audio_stream)
        
        return respuesta_texto
        
    except Exception as e:
        print(f"❌ Error en el cerebro de Annubis: {e}")
        return "Lo lamento Señor, he experimentado un percance en mis sistemas internos."

if __name__ == "__main__":
    # Una prueba rápida en texto para validar que las llaves funcionen de una
    test_orden = "Hola Annubis, confirma el estado de los sistemas en línea."
    procesar_orden_annubis(test_orden)