from voiceGen import TTSGenerator

text = """
    India is a place full of surprises and unforgettable moments. From the snow capped peaks of the Himalayas to the sunlit beaches of the south, every region has its own character. 
    Festivals fill the streets with color and energy, markets overflow with spices and handmade treasures, and the food is a delicious adventure. Ancient monuments stand beside bustling cities, and the warmth of the people makes every visit feel personal. 
    With its music, culture, landscapes, and spirit, India leaves a mark that stays with you long after you leave.
"""

def voiceGen(text: str = None) -> bool:
    if text is None:
        return False

    try:
        generator = TTSGenerator(output_dir="output")
        generator.generate(text, voice="af_heart")
        generator.stitch_audio(output_file="final_output.wav")
        return True
    except Exception as e:
        print(f"Error generating audio: {e}")
        return False


if __name__ == "__main__":
    voiceGen(text)

