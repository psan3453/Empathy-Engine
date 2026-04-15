# 🎙️ Empathy Engine
### AI-Powered Emotionally Expressive Text-to-Speech

> A web service that detects the emotion in your text and speaks it back with a matching voice — fast and loud for excitement, slow and heavy for frustration, uppercase and forceful for anger.

---

## 📌 What It Does

Empathy Engine bridges the gap between raw text and human-like audio. Instead of robotic, monotone speech, it:

1. **Analyzes** your input text for emotional tone using VADER Sentiment Analysis
2. **Classifies** the emotion into one of 5 categories: `excited`, `happy`, `neutral`, `frustrated`, `angry`
3. **Modulates** the TTS voice parameters (rate + volume) to match that emotion
4. **Applies text effects** to further reinforce the emotion before speaking
5. **Outputs** a `.wav` audio file and plays it instantly in the browser

---

## 🗂️ Project Structure

```
empathy_engine/
│
├── app.py              # Flask web app (routes + orchestration)
├── emotion.py          # Emotion detection using VADER Sentiment
├── tts_engine.py       # TTS voice modulation using pyttsx3
├── requirements.txt    # Python dependencies
├── README.md           # You are here
│
├── templates/
│   └── index.html      # Web UI (textarea + audio player)
│
└── output/
    └── output.wav      # Generated audio (auto-created on first run)
```

---

## ⚙️ Setup & Installation

### 1. Clone the Repository

```bash
git clone https://github.com/psan3453/Empathy-Engine.git
cd Empathy-Engine
```

### 2. Create a Virtual Environment (Recommended)

```bash
python -m venv venv

# On Windows:
venv\Scripts\activate

```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```
`

### 4. Run the App

```bash
python app.py
```

Open your browser and go to: **http://127.0.0.1:5000**

---

## 🚀 How to Use

1. Type or paste any sentence into the text box
2. Click **Detect & Speak**
3. The app will:
   - Show you the detected emotion as a colored badge
   - Play the generated audio automatically in the browser
4. Try these examples to hear the difference:
   - `"This is the best day of my life!"` → excited
   - `"I really enjoyed working on this project"` → happy
   - `"The meeting is scheduled for 3pm"` → neutral
   - `"This keeps happening over and over again"` → frustrated
   - `"I cannot believe this happened again"` → angry

---

## 🎥 Demo

### UI Preview
![UI](assets/ui.png)

### Audio Samples
- [Excited](output/excited.wav)
- [Angry](output/angry.wav)
- [frustrated](output/frustrated.wav)
- [happy](output/happy.wav)
- [neutral](output/neutral.wav)

OR  
👉 [Watch Demo](https://drive.google.com/drive/folders/1gOc9C7M_vgAqqgq_8POpFF5uc53x6Re6?usp=sharing)

## 🧠 How It Works

### Step 1 — Emotion Detection (`emotion.py`)

Uses **VADER (Valence Aware Dictionary and sEntiment Reasoner)** to compute a compound sentiment score between -1.0 (most negative) and +1.0 (most positive).

| Compound Score | Emotion Detected |
|---|---|
| ≥ 0.6 | excited |
| ≥ 0.2 | happy |
| ≤ -0.6 | angry |
| ≤ -0.2 | frustrated |
| between -0.2 and 0.2 | neutral |

```python
scores = analyzer.polarity_scores(text)
compound = scores['compound']
```

---

### Step 2 — Voice Modulation (`tts_engine.py`)

Two vocal parameters are modulated via `pyttsx3`:

| Emotion | Rate (WPM) | Volume | Why |
|---|---|---|---|
| excited | 220 | 1.0 | Fast + full volume = energy |
| happy | 210 | 0.95 | Upbeat but controlled |
| neutral | 160 | 0.8 | Normal conversational pace |
| frustrated | 120 | 0.7 | Slow + quiet = reluctant, heavy |
| angry | 110 | 1.0 | Slowest + loudest = forceful |

---

### Step 3 — Text Effects (`add_emotion_effects()`)

Beyond just changing rate and volume, the text itself is modified before speaking to further reinforce the emotion:

| Emotion | Text Effect | Example |
|---|---|---|
| excited | `!!!` appended | `"Great news!!!"` |
| happy | ` :)` appended | `"Good results :)"` |
| frustrated | `...` pause every 3 words | `"This keeps... happening over... and over"` |
| angry | Entire text UPPERCASED | `"I CANNOT BELIEVE THIS"` |
| neutral | No change | `"The meeting is at 3pm"` |

This two-layer approach (voice parameters + text manipulation) creates a more convincing and noticeable emotional difference in the audio output.

---

### Step 4 — Web Interface (`app.py` + `index.html`)

Built with **Flask**. Two routes:

- `GET /` → renders the input form
- `POST /generate` → runs emotion detection + TTS, returns emotion badge + audio player
- `GET /output/<filename>` → serves the generated `.wav` file to the browser

---

## 📦 Dependencies

| Library | Purpose |
|---|---|
| `flask` | Web framework |
| `pyttsx3` | Offline Text-to-Speech engine |
| `vaderSentiment` | Sentiment/emotion analysis |
| `transformers` | (Available for upgrade to deep learning models) |
| `torch` | (Required by transformers) |

---

## 🧪 Testing Each Component Individually

You can test each module on its own before running the full app:

```bash
# Test emotion detection only
python emotion.py

# Test TTS + voice modulation only (generates .wav files in output/)
python tts_engine.py

# Run the full web app
python app.py
```

---


