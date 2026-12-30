"""Text cleaning shared by training and the app, so the two cannot drift apart."""
import re

URL = re.compile(r"(?:https?://|www\.)\S+", re.I)
ASK = re.compile(r"\b(pay|fee|verify|confirm|password|login|log in|claim|otp|kyc)\b", re.I)


def clean(text):
    t = URL.sub(" urltoken ", str(text).lower())
    t = re.sub(r"\S+@\S+\.\w+", " emailtoken ", t)
    t = re.sub(r"[$£€₹]", " moneytoken ", t)
    return re.sub(r"\d{5,}", " numbertoken ", t)


def link_with_request(text):
    """A warning rule only. It never turns a message into spam by itself."""
    return bool(URL.search(text) and ASK.search(text))


def stats(text):
    """Nine simple signals about the shape of a message."""
    t = str(text)
    n = max(len(t), 1)
    return {
        "words": len(t.split()),
        "characters": len(t),
        "capital ratio": sum(c.isupper() for c in t) / n,
        "digit ratio": sum(c.isdigit() for c in t) / n,
        "symbol ratio": sum(not c.isalnum() and not c.isspace() for c in t) / n,
        "exclamations": t.count("!"),
        "has money": int(bool(re.search(r"[$£€₹]", t))),
        "has link": int(bool(URL.search(t))),
        "has long number": int(bool(re.search(r"\d{10,}", t))),
    }


def stats_matrix(texts):
    return [list(stats(t).values()) for t in texts]
