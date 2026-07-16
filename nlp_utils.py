"""Cleans up raw text before it hits the matcher: lowercase, tokenize, drop stopwords, lemmatize."""

import re
import string

import nltk

_REQUIRED_NLTK_DATA = [
    ("tokenizers/punkt", "punkt"),
    ("tokenizers/punkt_tab", "punkt_tab"),
    ("corpora/stopwords", "stopwords"),
    ("corpora/wordnet", "wordnet"),
    ("corpora/omw-1.4", "omw-1.4"),
]


def ensure_nltk_data():
    """Grab whatever NLTK data is missing. Only downloads the first time it's run."""
    for path, package in _REQUIRED_NLTK_DATA:
        try:
            nltk.data.find(path)
        except LookupError:
            nltk.download(package, quiet=True)


ensure_nltk_data()

from nltk.corpus import stopwords  # noqa: E402
from nltk.stem import WordNetLemmatizer  # noqa: E402
from nltk.tokenize import word_tokenize  # noqa: E402

_STOPWORDS = set(stopwords.words("english"))
_LEMMATIZER = WordNetLemmatizer()
_PUNCT_TABLE = str.maketrans("", "", string.punctuation)


def preprocess(text):
    """Lowercase, strip punctuation, tokenize, remove stopwords, and lemmatize."""
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9\s]", " ", text.translate(_PUNCT_TABLE))
    tokens = word_tokenize(text)
    cleaned = [
        _LEMMATIZER.lemmatize(token)
        for token in tokens
        if token not in _STOPWORDS and token.isalnum()
    ]
    return " ".join(cleaned)
