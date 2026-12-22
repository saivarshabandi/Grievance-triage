from collections import Counter
from flask import Flask, render_template, request
from model import classify, find_duplicate

app = Flask(__name__)
history = []  # kept in memory; cleared on restart

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        text = request.form.get("complaint", "").strip()[:500]
        if text:
            category, confidence = classify(text)
            dup = find_duplicate(text, [h["text"] for h in history])
            result = {"category": category, "confidence": confidence,
                      "urgent": category == "Safety",
                      "duplicate": history[dup[0]]["text"] if dup else None}
            history.append({"text": text, "category": category})
            del history[:-50]
    counts = Counter(h["category"] for h in history)
    return render_template("index.html", result=result, history=history[::-1], counts=counts.most_common())

if __name__ == "__main__":
    app.run()

