import csv
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.model_selection import GroupKFold, cross_val_predict
from sklearn.pipeline import make_pipeline
from data import generate, TEMPLATES

def build():
    return make_pipeline(TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), sublinear_tf=True),
                         LogisticRegression(max_iter=1000, C=5))

def my_rows(path=Path(__file__).with_name("my_complaints.csv")):
    """Extra complaints: (text, category, group)."""
    if not path.exists():
        return []
    rows = []
    with open(path, encoding="utf-8-sig", newline="") as f:
        for line, r in enumerate(csv.DictReader(f), start=2):
            text, label = (r.get("text") or "").strip(), (r.get("category") or "").strip()
            if not text:
                continue
            if label not in TEMPLATES:
                raise ValueError(f"my_complaints.csv line {line}: unknown category '{label}'")
            rows.append((text, label, text))
    return rows

mine = my_rows()
rows = generate() + mine
texts, labels, groups = map(list, zip(*rows))
classifier = build().fit(texts, labels)

def classify(text):
    probs = classifier.predict_proba([text])[0]
    i = probs.argmax()
    return classifier.classes_[i], round(float(probs[i]), 2)

def find_duplicate(text, previous, threshold=0.6):
    """Return (index, score) of the most similar earlier complaint, or None."""
    if not previous:
        return None
    vec = classifier.named_steps["tfidfvectorizer"]
    scores = cosine_similarity(vec.transform([text]), vec.transform(previous))[0]
    i = int(scores.argmax())
    return (i, round(float(scores[i]), 2)) if scores[i] >= threshold else None

def is_telugu(text):
    return any("\u0c00" <= ch <= "\u0c7f" for ch in text)

def report():
    """Each sentence is scored by a model that did not train on it."""
    pred = cross_val_predict(build(), texts, labels, groups=groups, cv=GroupKFold(5))
    n_synth = len(rows) - len(mine)
    sets = {"All": range(len(rows)),
            "Extra complaints": range(n_synth, len(rows)),
            "Telugu": [i for i, t in enumerate(texts) if is_telugu(t)]}
    for name, idx in sets.items():
        if len(idx):
            acc = sum(pred[i] == labels[i] for i in idx) / len(idx)
            print(f"{name}: {acc:.1%} of {len(idx)} sentences")

if __name__ == "__main__":
    report()