# Grievance Triage

A small demo that sorts electricity-consumer complaints into six categories, flags safety
complaints and spots likely duplicates. Built with Python, scikit-learn (character TF-IDF and logistic
regression) and Flask. Built with AI assistance.

**Data:** synthetic sentences written for this demo (`data.py`). No real consumer data.

**Accuracy:** about 62% on sentence templates not seen in training (chance is about 17%).
The training set has only 30 distinct sentences, so more varied data is the next step.

## Run
    pip install -r requirements.txt pytest
    python model.py      # accuracy
    python -m pytest
    python app.py        # http://127.0.0.1:5000

## Deploy on Render
New > Web Service > choose this repository.
Build command: `pip install -r requirements.txt`
Start command: `gunicorn app:app`

## Limits
English only, small synthetic data, history is cleared on restart.
