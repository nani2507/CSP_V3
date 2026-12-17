
import os
import tempfile

import speech_recognition as sr
from pydub import AudioSegment


def speech_to_text(audio_path):
    if not os.path.isfile(audio_path):
        raise FileNotFoundError(f"Audio file not found: {audio_path}")

    recognizer = sr.Recognizer()
    wav_path = None

    try:
        extension = os.path.splitext(audio_path)[1].lower()

        if extension == ".wav":
            wav_path = audio_path
        else:
            # Convert browser-recorded WebM audio to WAV.
            audio = AudioSegment.from_file(audio_path)

            with tempfile.NamedTemporaryFile(
                suffix=".wav", delete=False
            ) as temp_file:
                wav_path = temp_file.name

            audio.export(wav_path, format="wav")

        with sr.AudioFile(wav_path) as source:
            audio_data = recognizer.record(source)

        print("\n========== AUDIO SENT TO GOOGLE ==========")
        print("Original file:", os.path.abspath(audio_path))
        print("WAV file:", os.path.abspath(wav_path))
        print("Audio duration:", round(len(audio_data.frame_data) / (
            audio_data.sample_rate * audio_data.sample_width
        ), 2), "seconds")
        print("==========================================\n")

        text = recognizer.recognize_google(
            audio_data,
            language="te-IN"
        )

        print("\n========== GOOGLE TRANSCRIPTION ==========")
        print(repr(text))
        print("==========================================\n")

        return text

    except sr.UnknownValueError:
        raise RuntimeError(
            "Google Speech Recognition could not understand the audio."
        )
    except sr.RequestError as e:
        raise RuntimeError(
            f"Google Speech Recognition request failed: {e}"
        )
    finally:
        if wav_path and wav_path != audio_path:
            try:
                os.remove(wav_path)
            except OSError:
                pass
