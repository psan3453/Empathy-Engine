import pyttsx3
import os

# Strong Emotion Profiles (more noticeable differences)
EMOTION_PROFILES = {
    "excited": {
        "rate": 220,
        "volume": 1.0,
    },
    "happy": {
        "rate": 210,
        "volume": 0.95,
    },
    "neutral": {
        "rate": 160,
        "volume": 0.8,
    },
    "frustrated": {
        "rate": 120,
        "volume": 0.7,
    },
    "angry": {
        "rate": 110,
        "volume": 1.0,
    }
}


def add_emotion_effects(text, emotion):
    if emotion == "excited":
        return text + "!!!"

    elif emotion == "angry":
        return text.upper()

    elif emotion == "frustrated":
        words = text.split()
        new_text = ""
        
        for i, word in enumerate(words):
            new_text += word + " "
            if i % 3 == 2:   # pause after every 3 words
                new_text += "... "
        
        return new_text.strip()

    elif emotion == "happy":
        return text + " :)"

    return text


def speak_with_emotion(text: str, emotion: str, output_path: str = "output/output.wav") -> str:
    """
    Generate speech with emotional modulation
    """

    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Fallback to neutral
    profile = EMOTION_PROFILES.get(emotion, EMOTION_PROFILES["neutral"])

    # Apply text effects
    modified_text = add_emotion_effects(text, emotion)

    # Init TTS engine
    engine = pyttsx3.init()

    # Apply voice settings
    engine.setProperty("rate", profile["rate"])
    engine.setProperty("volume", profile["volume"])

    # Save audio
    engine.save_to_file(modified_text, output_path)
    engine.runAndWait()

    print(f"[TTS] Emotion: {emotion}")
    print(f"[TTS] Rate: {profile['rate']}, Volume: {profile['volume']}")
    print(f"[TTS] Saved: {output_path}")

    return output_path


# Test
if __name__ == "__main__":
    samples = [
        ("This is absolutely amazing and wonderful", "excited"),
        ("I am really happy with the results", "happy"),
        ("The meeting is at 3pm today", "neutral"),
        ("This is getting very annoying", "frustrated"),
        ("I am so angry right now", "angry"),
    ]

    for text, emotion in samples:
        path = f"output/{emotion}.wav"
        speak_with_emotion(text, emotion, path)
        print(f"Generated: {path}\n")