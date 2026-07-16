"""Matches a user's question against the FAQ list with TF-IDF + cosine similarity."""

import json

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from nlp_utils import preprocess

DEFAULT_FALLBACK = (
    "Hmm, I'm not sure I follow. Could you rephrase that, or ask me something about "
    "orders, returns, payments, shipping, or your account?"
)


class FAQMatcher:
    def __init__(self, faq_path="faqs.json", similarity_threshold=0.3):
        self.similarity_threshold = similarity_threshold
        with open(faq_path, "r", encoding="utf-8") as f:
            self.faqs = json.load(f)

        self._questions = [faq["question"] for faq in self.faqs]
        self._processed_questions = [preprocess(q) for q in self._questions]

        self.vectorizer = TfidfVectorizer()
        self._question_vectors = self.vectorizer.fit_transform(self._processed_questions)

    def get_response(self, user_query):
        best_match, score = self._best_match(user_query)
        if best_match is None or score < self.similarity_threshold:
            return DEFAULT_FALLBACK, score, None
        return best_match["answer"], score, best_match["question"]

    def _best_match(self, user_query):
        processed_query = preprocess(user_query)
        if not processed_query:
            return None, 0.0

        query_vector = self.vectorizer.transform([processed_query])
        similarities = cosine_similarity(query_vector, self._question_vectors)[0]

        best_index = similarities.argmax()
        best_score = similarities[best_index]
        return self.faqs[best_index], float(best_score)

    def top_matches(self, user_query, k=3):
        """Handy for debugging: see the top-k candidates instead of just the winner."""
        processed_query = preprocess(user_query)
        if not processed_query:
            return []

        query_vector = self.vectorizer.transform([processed_query])
        similarities = cosine_similarity(query_vector, self._question_vectors)[0]
        ranked = sorted(
            zip(self.faqs, similarities), key=lambda pair: pair[1], reverse=True
        )[:k]
        return [(faq["question"], faq["answer"], float(score)) for faq, score in ranked]
