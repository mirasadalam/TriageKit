import csv
import math
import re
from collections import Counter, defaultdict
from pathlib import Path


def tokens(text):
    return re.findall(r"[a-z0-9]+", text.lower())


def load(name):
    with Path(__file__).with_name(name).open(encoding="utf8") as stream:
        return list(csv.reader(stream))[1:]


class Router:
    """Multinomial naive Bayes with additive smoothing and abstention."""

    def __init__(self, rows):
        self.docs = Counter()
        self.words = defaultdict(Counter)
        self.vocab = set()
        for label, message in rows:
            terms = tokens(message)
            self.docs[label] += 1
            self.words[label].update(terms)
            self.vocab.update(terms)

    def route(self, message, threshold=0.70):
        known = sorted(set(tokens(message)) & self.vocab)
        if not known:
            return "Manual review", "No known terms"
        scores = {}
        for label, counts in self.words.items():
            total = counts.total() + len(self.vocab)
            scores[label] = math.log(self.docs[label]) + sum(
                math.log((counts[t] + 1) / total)
                for t in tokens(message) if t in self.vocab
            )
        best = max(scores, key=scores.get)
        share = 1 / sum(math.exp(s - scores[best]) for s in scores.values())
        decision = best if share >= threshold else "Manual review"
        return decision, f"Top class {best} · model score {share:.1%} · terms: {', '.join(known)}"


def evaluate():
    model = Router(load("train.csv"))
    tests = load("holdout.csv")
    for cutoff in (0.5, 0.7, 0.9):
        pairs = [(y, model.route(x, cutoff)[0]) for y, x in tests]
        routed = [(y, p) for y, p in pairs if p != "Manual review"]
        correct = sum(y == p for y, p in routed)
        print(f"Threshold {cutoff}: routed {len(routed)}/{len(pairs)}, correct {correct}/{len(routed)}")
        for (actual, predicted), n in sorted(Counter(pairs).items()):
            print(f"  {actual} -> {predicted}: {n}")


if __name__ == "__main__":
    evaluate()
