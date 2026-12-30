"""Train, pick the model and cutoff on validation data, then test once.

    python train.py                    # bundled SMS data
    python train.py --extra mail.csv   # add your own data (columns: text,label; 1 = spam)
"""
import argparse
import json

import joblib
import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.base import clone
from sklearn.calibration import CalibratedClassifierCV
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (ConfusionMatrixDisplay, f1_score, precision_score,
                             recall_score)
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline, make_pipeline, make_union
from sklearn.preprocessing import FunctionTransformer, MaxAbsScaler
from sklearn.svm import LinearSVC
from xgboost import XGBClassifier

from common import clean, stats_matrix

parser = argparse.ArgumentParser()
parser.add_argument("--extra", help="extra CSV with text,label columns")
args = parser.parse_args()

data = pd.read_csv("data/sms_spam_dataset_enriched_5572.csv", low_memory=False)
data = data.rename(columns={"body": "text"})[["text", "label"]]
if args.extra:
    data = pd.concat([data, pd.read_csv(args.extra)[["text", "label"]]])
data = data.dropna().drop_duplicates("text")

X_train, X_rest, y_train, y_rest = train_test_split(
    data.text, data.label.astype(int), test_size=0.3, stratify=data.label, random_state=42)
X_val, X_test, y_val, y_test = train_test_split(
    X_rest, y_rest, test_size=0.5, stratify=y_rest, random_state=42)

models = {
    "Naive Bayes": MultinomialNB(alpha=0.1),
    "Logistic regression": LogisticRegression(C=10, class_weight="balanced", max_iter=2000),
    "Linear SVM": CalibratedClassifierCV(LinearSVC(class_weight="balanced"), cv=3),
    "Random forest": RandomForestClassifier(n_estimators=200, class_weight="balanced",
                                            n_jobs=-1, random_state=42),
    "XGBoost": XGBClassifier(n_estimators=200, max_depth=5, learning_rate=0.1,
                             random_state=42),
    "Neural network (MLP)": MLPClassifier(hidden_layer_sizes=(128, 64), early_stopping=True,
                                          random_state=42),
}

best, comparison, pipes = None, [], {}
for name, model in models.items():
    for use_stats in (False, True):
        parts = [
            TfidfVectorizer(preprocessor=clean, ngram_range=(1, 2), min_df=2,
                            sublinear_tf=True, max_features=4000),
            TfidfVectorizer(preprocessor=clean, analyzer="char_wb", ngram_range=(3, 5),
                            min_df=3, sublinear_tf=True, max_features=8000),
        ]
        if use_stats:
            parts.append(make_pipeline(FunctionTransformer(stats_matrix), MaxAbsScaler()))
        pipe = Pipeline([("features", make_union(*parts)), ("model", clone(model))])
        probs = pipe.fit(X_train, y_train).predict_proba(X_val)[:, 1]
        cutoffs = np.arange(0.2, 0.81, 0.05)
        scores = [f1_score(y_val, probs >= c) for c in cutoffs]
        i = int(np.argmax(scores))
        label = "text + message stats" if use_stats else "text only"
        print(f"{name} ({label}): validation F1 {scores[i]:.4f}")
        comparison.append({"Model": name, "Features": label,
                           "Validation F1": round(scores[i], 4), "Cutoff": round(float(cutoffs[i]), 2)})
        if name not in pipes or scores[i] > pipes[name][2]:
            pipes[name] = (pipe, float(cutoffs[i]), scores[i])
        if best is None or scores[i] > best[0]:
            best = (scores[i], name, pipe, float(cutoffs[i]))

_, name, pipe, cutoff = best
pred = pipe.predict_proba(X_test)[:, 1] >= cutoff
metrics = {"precision": precision_score(y_test, pred), "recall": recall_score(y_test, pred),
           "f1": f1_score(y_test, pred), "test_messages": len(y_test)}
joblib.dump({"pipe": pipe, "cutoff": cutoff, "name": name, "metrics": metrics,
             "comparison": comparison,
             "all": {n: (p, c) for n, (p, c, _) in pipes.items()}}, "model.joblib")
print("Chosen:", name, "| test:", json.dumps(metrics))

ConfusionMatrixDisplay.from_predictions(y_test, pred, display_labels=["Legitimate", "Spam"])
plt.title(f"{name}: test messages")
plt.tight_layout()
plt.savefig("reports/confusion_matrix.png", dpi=150)
plt.close()
table = pd.DataFrame(comparison).pivot(index="Model", columns="Features", values="Validation F1")
table.plot.barh(xlim=(0.9, 1.0), figsize=(8, 5), title="Validation F1")
plt.tight_layout()
plt.savefig("reports/model_comparison.png", dpi=150)
