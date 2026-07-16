# FAQ Chatbot using NLP

A simple FAQ chatbot built with Python, NLTK, scikit-learn, and Flask. It answers user questions by matching them against a set of stored FAQs using TF-IDF vectorization and cosine similarity. Comes with both a command-line version and a web chat UI.

## Features

- FAQ-based question answering
- NLP preprocessing with NLTK (lowercasing, tokenization, stopword removal, lemmatization)
- TF-IDF vectorization of FAQ questions
- Cosine similarity for matching user queries to FAQs
- Confidence threshold so it doesn't guess wildly on unrelated questions
- Command-line chatbot (chatbot_cli.py)
- Flask web chat UI (app.py)
- Easy to customize FAQ dataset (faqs.json)

## Technologies used

Python 3, Flask, NLTK, scikit-learn, NumPy, HTML/CSS/JavaScript

## Project structure

```
codealpha_chatbot/
├── app.py              Flask web application
├── chatbot_cli.py      command-line chatbot
├── matcher.py          FAQMatcher: TF-IDF + cosine similarity matching
├── nlp_utils.py         NLP preprocessing (tokenize, remove stopwords, lemmatize)
├── faqs.json            FAQ dataset (question, answer, tags)
├── requirements.txt
├── templates/
│   └── index.html      chat UI page
└── static/
    ├── style.css
    └── script.js
```

## How it works

1. The user enters a question, either through the CLI or the web chat UI.
2. The question gets preprocessed (nlp_utils.preprocess): lowercased, punctuation stripped, tokenized, stopwords removed, lemmatized.
3. All FAQ questions are converted into TF-IDF vectors when FAQMatcher is initialized.
4. The preprocessed query is vectorized and compared against every FAQ using cosine similarity.
5. The FAQ with the highest similarity score is returned as the answer.
6. If the best score is below the similarity threshold (default 0.3), the bot falls back to asking the user to rephrase instead of guessing.

## Installation

From the project directory:

```bash
pip install -r requirements.txt
```

NLTK data (punkt, stopwords, wordnet) downloads automatically the first time you run the app, if it isn't already present.

## Running it

Command-line version:

```bash
python chatbot_cli.py
```

Type your question at the prompt. Type quit, exit, or bye to leave.

Web version:

```bash
python app.py
```

Then open http://127.0.0.1:5000 in your browser.

## Example

You: How can I track my order?
FAQ Bot: You can track your order by logging into your account and visiting the 'My Orders' section. You'll also receive a tracking link via email and SMS once your order is shipped.

You: What is your return policy?
FAQ Bot: We offer a 30-day return policy on most items. Products must be unused, in their original packaging, and accompanied by the receipt or proof of purchase.

You: Who won the World Cup?
FAQ Bot: Hmm, I'm not sure I follow. Could you rephrase that, or ask me something about orders, returns, payments, shipping, or your account?

## Customizing FAQs

All FAQs live in faqs.json as a list of objects with question, answer, and optional tags:

```json
{
    "question": "How can I track my order?",
    "answer": "You can track your order by logging into your account and visiting the 'My Orders' section.",
    "tags": ["order", "tracking", "shipping"]
}
```

Add, remove, or edit entries there to change what the bot knows, no source code changes needed. Right now the dataset covers order tracking, returns/refunds, shipping, payments, account management, and general support topics.

## Requirements

flask, nltk, scikit-learn, numpy

## Possible future improvements

Intent classification, voice-based interaction, database-backed FAQ storage, deep learning-based response matching, multi-language support, context-aware multi-turn conversations.

## Author

Hreetik, CodeAlpha Python Programming Internship
