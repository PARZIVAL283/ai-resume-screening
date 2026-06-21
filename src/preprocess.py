import nltk
import re
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# Download only once
nltk.download('punkt')
nltk.download('stopwords')

# Load stopwords ONCE (critical fix)
STOP_WORDS = set(stopwords.words('english'))

def preprocess_text(text):

    # Safety check
    if not isinstance(text, str):
        text = str(text)

    # Lowercase
    text = text.lower()

    # Remove special characters (faster than token filtering alone)
    text = re.sub(r'[^a-zA-Z\s]', ' ', text)

    # Tokenize
    words = word_tokenize(text)

    # Filter
    filtered_words = [
        word for word in words
        if word not in STOP_WORDS and len(word) > 1
    ]

    return " ".join(filtered_words)