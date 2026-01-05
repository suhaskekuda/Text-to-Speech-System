from pathlib import Path
from kokoro import KPipeline
import soundfile as sf
import warnings
import os

import numpy as np
warnings.filterwarnings("ignore")

# The `TTSGenerator` class in Python generates audio from text using specified voices and saves the
# output in an output folder, with the ability to stitch the generated audio files into one final
# file.
class TTSGenerator:
    def __init__(self, output_dir: str = "output"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.pipeline = KPipeline(lang_code="a")
    
    def generate(self, text: str, voice: str = "af_heart") -> None:
        """
        This Python function generates audio from text using a specified voice and saves it to an output
        folder.
        
        :param text: The `text` parameter in the `generate` method is a string that represents the text
        from which audio will be generated. This text will be converted into speech using the specified
        voice (or the default voice "af_heart" if no voice is provided)
        :type text: str
        :param voice: The `voice` parameter in the `generate` method is used to specify the voice or
        accent that will be used for generating the audio from the input text. By default, the value is
        set to "af_heart", but you can provide a different voice as needed. The `voice` parameter,
        defaults to af_heart
        :type voice: str (optional)
        """
        
        generator = self.pipeline(text, voice=voice)
        
        for i, (gs, ps, audio) in enumerate(generator):
            output_file = self.output_dir / f"{i}.wav"
            sf.write(output_file, audio, 24000)
            print(f"Saved {output_file}")

    def stitch_audio(self, output_file: str = "final_output.wav") -> None:
        """
        The `stitch_audio` function stitches all generated audio files into one final file.
        
        :param output_file: The `output_file` parameter in the `stitch_audio` method is a string that
        specifies the name of the final output file that will contain the stitched audio. By default, if
        no value is provided for `output_file`, the final output file will be named "final_output.wav".
        You can, defaults to final_output.wav
        :type output_file: str (optional)
        :return: None
        """
        
        audio_files = sorted(self.output_dir.glob("*.wav"), 
                           key=lambda p: int(p.stem) if p.stem.isdigit() else float('inf'))
        
        print("Stitching {} audio files : {}".format(len(audio_files), " -> ".join(map(str, audio_files))))
        if not audio_files:
            print("No audio files found to stitch.")
            return
        
        combined_audio = []
        for audio_file in audio_files:
            audio, _ = sf.read(audio_file)
            combined_audio.append(audio)
        
        stitched_audio = np.concatenate(combined_audio)
        output_path = self.output_dir / output_file
        sf.write(output_path, stitched_audio, 24000)
        print(f"Stitched audio saved to {output_path}")
