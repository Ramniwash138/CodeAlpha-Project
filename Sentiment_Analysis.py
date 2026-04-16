import pandas as pd
from textblob import TextBlob
import re

data = {
    "ReviewID": [1, 2, 3, 4, 5, 6, 7, 8],
    "Review": [
        "This product is amazing and works perfectly.",
        "Very bad quality, not recommended.",
        "It is okay, nothing special.",
        "I love this item, excellent experience.",
        "Worst purchase ever, very disappointed.",
        "Good value for money.",
        "Average product.",
        "Fantastic and useful!"
    ]
}

df = pd.DataFrame(data)

def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z\s]", "", text)
    return text

def get_sentiment(text):
    polarity = TextBlob(text).sentiment.polarity
    if polarity > 0.1:
        return "Positive"
    elif polarity < -0.1:
        return "Negative"
    else:
        return "Neutral"

df["Clean_Review"] = df["Review"].apply(clean_text)
df["Polarity"] = df["Clean_Review"].apply(lambda x: TextBlob(x).sentiment.polarity)
df["Sentiment"] = df["Clean_Review"].apply(get_sentiment)

print(df)
print("\nSentiment Count:\n", df["Sentiment"].value_counts())