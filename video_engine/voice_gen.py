import asyncio
import edge_tts
import os

TEXT_DIR = "stories"
AUDIO_DIR = "output/audio"

async def generate_voice(text, filename, voice="en-US-ChristopherNeural"):
    if not os.path.exists(AUDIO_DIR):
        os.makedirs(AUDIO_DIR)
    
    communicate = edge_tts.Communicate(text, voice)
    output_path = os.path.join(AUDIO_DIR, f"{filename}.mp3")
    await communicate.save(output_path)
    print(f"[OK] Audio generado en: {output_path}")

    return output_path

if __name__ == "__main__":
    # Historia de prueba (AITA: Charging girlfriend rent)
    test_story = """
    AITA for charging my girlfriend rent while she's on maternity leave?
    I've been with my girlfriend for 3 years. We split everything 50/50. 
    She recently had our first baby and is on maternity leave. 
    She says she can't afford her half of the rent because her pay is reduced. 
    I told her it's not my fault her job doesn't pay enough and that she should have saved up. 
    Now her family is calling me heartless. Am I the asshole?
    """
    
    asyncio.run(generate_voice(test_story, "test_story"))
