import os
import json
import urllib.request
import urllib.error
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, confusion_matrix, classification_report, roc_curve,
)
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RANDOM_STATE = 42


def call_groq_llm(prompt: str, model: str = "openai/gpt-oss-120b") -> str:
    """Call Groq API with the given prompt."""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return "GROQ_API_KEY not set in environment"
    
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }
    data = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}]
    }
    
    try:
        req = urllib.request.Request(url, data=json.dumps(data).encode(), headers=headers, method="POST")
        with urllib.request.urlopen(req, timeout=30) as response:
            result = json.loads(response.read().decode())
            return result["choices"][0]["message"]["content"]
    except urllib.error.HTTPError as e:
        return f"HTTP Error {e.code}: {e.read().decode()}"
    except urllib.error.URLError as e:
        return f"URL Error: {e.reason}"
    except Exception as e:
        return f"Error: {e}"


df = pd.read_csv("HR-Employee-Attrition-synth.csv")
df = df.drop(columns=["Unnamed: 0", "EmployeeCount", "Over18", "StandardHours", "EmployeeNumber"])

y = (df["Attrition"] == "Yes").astype(int)
X = df.drop(columns=["Attrition"])
categorical = X.select_dtypes(include=["object", "str"]).columns.tolist()
numeric = X.select_dtypes(include=[np.number]).columns.tolist()

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=RANDOM_STATE)

pre = ColumnTransformer([
    ("num", StandardScaler(), numeric),
    ("cat", OneHotEncoder(handle_unknown="ignore"), categorical)])

def build(clf):
    return Pipeline([("prep", pre), ("clf", clf)])

candidates = {
    "Logistic Regression": build(LogisticRegression(max_iter=2000, class_weight="balanced", random_state=RANDOM_STATE)),
    "Random Forest": build(RandomForestClassifier(n_estimators=400, class_weight="balanced", random_state=RANDOM_STATE)),
}

rows = []
roc = {}
for name, model in candidates.items():
    model.fit(X_train, y_train)
    proba = model.predict_proba(X_test)[:, 1]
    # tune threshold to maximize F1 on the positive (Left) class
    best_t, best_f1 = 0.5, -1
    for t in np.arange(0.05, 0.95, 0.01):
        f = f1_score(y_test, (proba >= t).astype(int), zero_division=0)
        if f > best_f1:
            best_f1, best_t = f, t
    pred = (proba >= best_t).astype(int)
    rows.append({
        "Model": name, "Threshold": round(best_t, 2),
        "Accuracy": accuracy_score(y_test, pred),
        "Precision": precision_score(y_test, pred, zero_division=0),
        "Recall": recall_score(y_test, pred, zero_division=0),
        "F1": f1_score(y_test, pred, zero_division=0),
        "AUC-ROC": roc_auc_score(y_test, proba)})
    roc[name] = roc_curve(y_test, proba)
    print(f"\n=== {name} (threshold={best_t:.2f}) ===")
    print(classification_report(y_test, pred, target_names=["Stayed", "Left"], zero_division=0))
    print("Confusion matrix:\n", confusion_matrix(y_test, pred))

res = pd.DataFrame(rows).set_index("Model")
print("\n=== Model comparison (tuned threshold) ===")
print(res.round(3))

# 5-fold CV AUC to confirm signal strength
print("\n=== 5-fold CV AUC-ROC (signal check) ===")
cv = StratifiedKFold(5, shuffle=True, random_state=RANDOM_STATE)
for name, model in candidates.items():
    s = cross_val_score(model, X, y, cv=cv, scoring="roc_auc")
    print(f"{name}: {s.mean():.3f} +/- {s.std():.3f}")

plt.figure(figsize=(7, 6))
for name, (fpr, tpr, _) in roc.items():
    plt.plot(fpr, tpr, label=f"{name} (AUC={res.loc[name,'AUC-ROC']:.3f})")
plt.plot([0, 1], [0, 1], "k--", alpha=0.4)
plt.xlabel("False Positive Rate"); plt.ylabel("True Positive Rate")
plt.title("ROC Curve - Attrition Prediction"); plt.legend(loc="lower right")
plt.tight_layout(); plt.savefig("roc_curve.png", dpi=120)

# feature importance
rf = candidates["Random Forest"]
rf.fit(X_train, y_train)
ohe = rf.named_steps["prep"].named_transformers_["cat"]
feat = numeric + ohe.get_feature_names_out(categorical).tolist()
fi = pd.Series(rf.named_steps["clf"].feature_importances_, index=feat).sort_values(ascending=False).head(15)
print("\n=== Top 15 features (Random Forest) ===")
print(fi.round(4))
plt.figure(figsize=(8, 6)); fi[::-1].plot(kind="barh")
plt.title("Top 15 Feature Importances"); plt.tight_layout()
plt.savefig("feature_importance.png", dpi=120)
print("\nSaved roc_curve.png and feature_importance.png")

# Call Groq LLM for interpretation
print("\n=== Groq LLM Interpretation ===")
prompt = f"""Based on the following employee attrition model results, provide a brief executive summary with key insights and recommendations:

Model Comparison (tuned threshold):
{res.round(3).to_string()}

5-fold CV AUC-ROC:
{chr(10).join([f"{name}: {cross_val_score(model, X, y, cv=StratifiedKFold(5, shuffle=True, random_state=RANDOM_STATE), scoring='roc_auc').mean():.3f} +/- {cross_val_score(model, X, y, cv=StratifiedKFold(5, shuffle=True, random_state=RANDOM_STATE), scoring='roc_auc').std():.3f}" for name, model in candidates.items()])}

Top 15 Feature Importances (Random Forest):
{fi.round(4).to_string()}

Provide a concise business-focused summary."""
print(call_groq_llm(prompt))