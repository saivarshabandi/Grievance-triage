# Grievance Triage

A small demo that sorts electricity-consumer complaints into six categories, flags safety
complaints and spots likely duplicates. Built with Python, scikit-learn (character TF-IDF and logistic
regression) and Flask. Built with AI assistance.

*Data:* synthetic English and Telugu complaints, generated with AI assistance. No real consumer data.

*Accuracy:* about 81% overall and 77% on the 30 Telugu sentences, on synthetic data.
Testing with real, varied complaints is the next step.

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
