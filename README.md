<div align="center">

# 📩 Spam Message Classifier

**Paste an SMS and see how likely it is to be spam.**

![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.9.1-F7931E?logo=scikitlearn&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.67.0-FF4B4B?logo=streamlit&logoColor=white)

### 🚀 [Try the live demo](https://spam-classifier-hxjyzytjpgyp9q2aycuwrb.streamlit.app/)
git add README.md
</div>

---

## 📚 Contents
[Features](#-features) • [How it works](#-how-it-works) • [Dataset](#-dataset) • [Results](#-results) • [Run locally](#-run-locally) • [Limitations](#-limitations) • [Roadmap](#-roadmap)

## ✨ Features
- Gives a spam probability for any message
- Shows a clear colour-coded verdict
- Warns when a message contains an `http` or `www` link

| Verdict | Rule |
|---|---|
| 🔴 **Spam** | Probability 70% or more |
| 🟡 **Suspicious** | 35% to below 70%, or a lower score with a link |
| 🟢 **Likely not spam** | Below 35% and no link detected |

## 🧠 How it works

```mermaid
flowchart LR
    A[SMS message] --> B[TF-IDF vectorizer]
    B --> C[Logistic Regression]
    C --> D[Spam probability]
    D --> E[Verdict]
```

**1. TF-IDF** turns text into numbers. A word scores higher when it appears often in a message but in few other messages.

**2. Logistic Regression** learns a weight for each word, adds them to a bias term and converts the total into a probability:

$$z = b + \sum_i w_i x_i \qquad P(\text{spam}) = \frac{1}{1 + e^{-z}}$$

Here `x` is a word's TF-IDF score, `w` its learned weight and `b` the bias. Balanced class weights give the rarer spam class more importance.

## 📊 Dataset

[UCI SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection), created by Tiago Almeida and José María Gómez Hidalgo.

| Stage | Messages |
|---|---|
| Original (4,827 ham, 747 spam) | 5,574 |
| After removing 403 duplicates | 5,171 |
| Training (80%) | 4,136 |
| Testing (20%) | 1,035 |

## 🎯 Results

Measured on the 1,035 test messages with a 50% cut-off. The app's three verdict levels were not separately evaluated.

| Accuracy | Spam precision | Spam recall | Spam F1 |
|:---:|:---:|:---:|:---:|
| **97.6%** | **89.6%** | **91.6%** | **90.6%** |

| | Predicted ham | Predicted spam |
|---|:---:|:---:|
| **Actual ham** | 890 ✅ | 14 ❌ |
| **Actual spam** | 11 ❌ | 120 ✅ |

## 💻 Run locally

```bash
git clone https://github.com/Abhinay222-cell/spam-classifier.git
cd spam-classifier
pip install -r requirements.txt
streamlit run app.py
```

**To retrain:** download the dataset, put the `SMSSpamCollection` file in a `data/` folder and run `python train.py`.

## 📁 Project structure

```
spam-classifier/
├── app.py              # Streamlit web app
├── train.py            # Training and evaluation
├── model.joblib        # Saved model
├── requirements.txt    # Libraries
└── README.md
```

## ⚠️ Limitations
- The data is old and mostly English, so newer scams can be missed. For example, a fake parcel delivery message scored only 46%.
- Links are detected but not opened or checked.
- Do not rely on this app alone to decide whether a message is safe.

## 🛣️ Roadmap
- [ ] Add recent scam and normal messages
- [ ] Support more languages
- [ ] Check links against a safety service

---

<div align="center">

Built by [Abhinay](https://github.com/Abhinay222-cell)

</div>
