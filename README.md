# MailGuard

Spam and scam message checker.

    pip install -r requirements.txt
    python train.py
    streamlit run app.py

Training data: UCI SMS Spam Collection (deduplicated). It is SMS, not email. Add email examples with `python train.py --extra mail.csv`.

## How it works
Text is cleaned (`common.py`), turned into word and character TF-IDF features, and optionally joined with nine message signals. Six models are compared on validation data (`train.py`). The analysis is in `notebooks/analysis.ipynb`.

## Limits
Trained on SMS, so email results are untested. Legitimate congratulation messages can be flagged as spam.
# Mailguard
