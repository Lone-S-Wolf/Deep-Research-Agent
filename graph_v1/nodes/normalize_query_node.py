import re
from typing import cast

from graph_v1.states import GraphState


# Custom tokens that could be injected with the query by the user
META_PREFIXES = [
    r"please",
    r"can you",
    r"could you",
    r"would you",
    r"i want to",
    r"i would like to",
    r"i need to",
    r"i am trying to",
    r"i'm trying to",
    r"help me",
    r"explain to me",
    r"explain about",
    r"tell me about",
    r"i'm confused about",
    r"i am confused about",
]

META_SENTENCE_MARKERS = [
    "help me",
    "understand",
    "explain",
    "tell me",
    "guide me",
]

STOPWORDS = {
    "me", "you", "them", "this", "that", "it", "i", "we",
    "is", "are", "was", "were", "be", "to", "about", "how", "so"
}


# Helper function to rank the parts of the query
def _score_sentence(sentence: str) -> int:
    tokens = re.findall(r"[a-zA-Z]+", sentence)
    score = 0

    # Penalize meta / assistive language
    for marker in META_SENTENCE_MARKERS:
        if marker in sentence:
            score -= 3

    # Penalize pronoun-heavy sentences
    pronouns = {"me", "you", "them", "it", "us", "we"}
    score -= sum(1 for t in tokens if t in pronouns)

    # Reward content-bearing words
    score += sum(1 for t in tokens if t not in STOPWORDS)

    return score


# Node-1
def normalize_query(state: "GraphState") -> "GraphState":
    raw = state["raw_query"]

    if not raw or not raw.strip():
        state["canonical_query"] = ""
        return cast("GraphState", state)

    text = raw.strip().lower()

    # Remove conversational prefixes
    for prefix in META_PREFIXES:
        text = re.sub(rf"^{prefix}\s+", "", text, flags=re.IGNORECASE)

    # Split into candidate sentences
    sentences = [
        s.strip()
        for s in re.split(r"[.!?]+", text)
        if s.strip()
    ]

    if not sentences:
        state["canonical_query"] = ""
        return cast("GraphState", state)

    # Selecting the most semantically useful sentence
    best_sentence = max(sentences, key=_score_sentence)

    # Cleanup filler suffixes
    best_sentence = re.sub(
        r"\b(in simple terms|in detail|step by step|from scratch)\b",
        "",
        best_sentence,
        flags=re.IGNORECASE,
    )

    best_sentence = re.sub(r"\s+", " ", best_sentence).strip()

    if len(best_sentence) < 3:
        state["canonical_query"] = ""
        return cast("GraphState", state)

    canonical_query = best_sentence[0].upper() + best_sentence[1:]
    state["canonical_query"] = canonical_query

    return cast("GraphState", state)
