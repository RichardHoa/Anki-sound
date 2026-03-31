import os
import soundfile as sf
from kokoro import KPipeline

def main():
    # Configuration
    input_file = 'words.txt'
    output_dir = 'audio'
    voice = 'af_heart' # Default voice
    lang_code = 'a' # American English

    # Create audio directory if it doesn't exist
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Read words from file
    if not os.path.exists(input_file):
        print(f"Error: {input_file} not found.")
        return

    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            # Extract words (handles '1. word' format)
            lines = [line.strip() for line in f if line.strip()]
            words = [line.split('. ')[-1] if '. ' in line else line for line in lines]
    except Exception as e:
        print(f"Error reading {input_file}: {e}")
        return

    if not words:
        print("No words found in words.txt")
        return

    print(f"Initializing Kokoro-82M pipeline for language '{lang_code}'...")
    print("Note: This may download model files on the first run.")
    try:
        pipeline = KPipeline(lang_code=lang_code)
    except Exception as e:
        print(f"Error initializing pipeline: {e}")
        print("Make sure 'espeak-ng' is installed and 'kokoro' library is available.")
        return

    print(f"Starting audio generation for {len(words)} words...")
    
    for word in words:
        filename = f"{word}.wav"
        filepath = os.path.join(output_dir, filename)
        
        if os.path.exists(filepath):
            print(f"Skipping '{word}', file already exists.")
            continue
            
        print(f"Generating audio for: {word}")
        try:
            # Generate the audio
            generator = pipeline(word, voice=voice, speed=1, split_pattern=None)
            
            # The pipeline returns a generator of (gs, ps, audio)
            for i, (gs, ps, audio) in enumerate(generator):
                # Save the audio as .wav
                sf.write(filepath, audio, 24000)
                break # Short words will only have one segment
                
        except Exception as e:
            print(f"Error generating audio for '{word}': {e}")

    print("\nDone! Audio files have been saved to the 'audio' directory.")

if __name__ == "__main__":
    main()
