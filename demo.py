"""Small, self-contained example of ranking component descriptions."""
from collections import Counter
from math import log, sqrt
import re


def tokens(text):
    return re.findall(r"[a-z0-9]+", text.lower())


def rank(query, documents):
    counts = [Counter(tokens(doc)) for doc in documents]
    vocab = set().union(*counts)
    idf = {w: 1 + log((1 + len(counts)) / (1 + sum(w in c for c in counts)))
           for w in vocab}

    def unit(count):
        weights = {w: count[w] * idf[w] for w in vocab}
        norm = sqrt(sum(x*x for x in weights.values())) or 1
        return {w: x / norm for w, x in weights.items()}

    q = unit(Counter(tokens(query)))
    scores = []
    for doc, count in zip(documents, counts):
        vec = unit(count)
        scores.append((sum(q[w] * vec[w] for w in vocab), doc))
    return sorted(scores, reverse=True)


if __name__ == "__main__":
    docs = ["SSD storage module", "RAM memory module", "Cooling fan"]
    for score, doc in rank("SSD storage", docs):
        print(f"{score:.3f}  {doc}")
