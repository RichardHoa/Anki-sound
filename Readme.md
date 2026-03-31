# AnkiSoundGenerator

AnkiSoundGenerator is a tool that generates high-quality speech for a list of words using the **Kokoro-82M** TTS model. It converts words from `words.txt` into `.wav` audio files suitable for Anki and other flashcard applications.

Inspired by and credited to [mrcraked/WordAudio](https://github.com/mrcraked/WordAudio).

## 📁 Project Structure

- `audio/` - Generated `.wav` files for each word.
- `main.py` - Consolidated Python script for word processing and audio generation.
- `words.txt` - Input file containing the list of words (one per line).
- `requirements.txt` - Python dependencies.

## 🚀 Installation

### 1. System Dependencies
The Kokoro-82M model requires `espeak-ng` for phoneme conversion.

- **macOS**: `brew install espeak-ng`
- **Linux (Ubuntu/Debian)**: `sudo apt-get install espeak-ng`
- **Windows**: Download and install from [espeak-ng releases](https://github.com/espeak-ng/espeak-ng/releases). Ensure it's added to your PATH.

### 2. Python Environment
It is recommended to use a virtual environment.

```sh
pip install -r requirements.txt
```

## 🔊 How to Generate Audio Files

1. Add your words to `words.txt` (one word per line).
2. Run the main script:

   ```sh
   python main.py
   ```
3. The generated `.wav` files will be saved in the `audio/` folder.

> [!NOTE]
> On the first run, the script will automatically download the Kokoro-82M model weights (approx. 82MB).

## 📜 License
This project is licensed under the MIT License. Feel free to use, modify, and distribute. Please credit [mrcracked](https://github.com/mrcracked) and this repository.
# Anki-sound
# Anki-sound
