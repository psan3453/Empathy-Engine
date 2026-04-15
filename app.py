from flask import Flask, render_template, request, send_from_directory
import os
from emotion import detect_emotion
from tts_engine import speak_with_emotion

app = Flask(__name__)

OUTPUT_DIR = "output"
os.makedirs(OUTPUT_DIR, exist_ok=True)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    text = request.form.get("text", "").strip()

    if not text:
        return render_template("index.html", error="Please enter some text.")

    # Step 1: Detect emotion
    emotion = detect_emotion(text)

    # Step 2: Generate modulated audio
    output_path = os.path.join(OUTPUT_DIR, "output.wav")
    speak_with_emotion(text, emotion, output_path)

    # Step 3: Pass results back to UI
    return render_template(
        "index.html",
        text=text,
        emotion=emotion,
        audio_file="output/output.wav"
    )


@app.route("/output/<filename>")
def serve_audio(filename):
    return send_from_directory(OUTPUT_DIR, filename)


if __name__ == "__main__":
    app.run(debug=True)