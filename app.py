import os, pandas as pd, gradio as gr
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

iris = load_iris()
X_tr, X_te, y_tr, y_te = train_test_split(
    iris.data, iris.target, test_size=0.2,
    random_state=42, stratify=iris.target)
model = LogisticRegression(max_iter=1000).fit(X_tr, y_tr)
print("Accuracy:", model.score(X_te, y_te))

def predict(sl, sw, pl, pw, threshold):
    p = model.predict_proba([[sl, sw, pl, pw]])[0]
    probs = {str(n): float(v) for n, v in zip(iris.target_names, p)}
    best = max(probs, key=probs.get)
    ok = probs[best] >= threshold
    text = f"{best} ({probs[best]:.0%})" if ok else "Emin değil"
    return text, probs

samples = [[5.1,3.5,1.4,0.2], [6.0,2.9,4.5,1.5], [6.9,3.1,5.4,2.1],
           [5.9,3.0,4.9,1.8], [4.8,3.0,1.4,0.1]]
os.makedirs("outputs", exist_ok=True)
pd.DataFrame([s + [predict(*s, 0.6)[0]] for s in samples],
    columns=["sepal_l","sepal_w","petal_l","petal_w","tahmin"]
).to_csv("outputs/sonuclar.csv", index=False)

gr.Interface(predict,
    [gr.Number(label=n) for n in iris.feature_names]
    + [gr.Slider(0, 1, value=0.6, label="Eşik")],
    [gr.Text(label="Tahmin"), gr.Label(label="Olasılıklar")]
).launch(share=True)
