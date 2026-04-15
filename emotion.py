from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()

def detect_emotion(text):
    scores = analyzer.polarity_scores(text)
    compound = scores['compound']

    if compound >= 0.6:
        return "excited"
    elif compound >= 0.2:
        return "happy"
    elif compound <= -0.6:
        return "angry"
    elif compound <= -0.2:
        return "frustrated"
    else:
        return "neutral"

# Test it
if __name__ == "__main__":
    test_sentences = [
        "This is absolutely amazing and wonderful!",
        "I am so angry right now.",
        "The meeting is at 3pm today."
    ]
    
    for sentence in test_sentences:
        emotion = detect_emotion(sentence)
        print(f"Text: {sentence}")
        print(f"Emotion: {emotion}\n")