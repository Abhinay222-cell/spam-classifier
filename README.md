# Spam Message Classifier

Web app that estimates whether an SMS is spam, using TF-IDF and Logistic Regression.

## Results (1,035 test messages)
- Accuracy: 98%
- Spam precision: 90%
- Spam recall: 92%

## Run it
1. Install: `pip install -r requirements.txt`
2. Start: `streamlit run app.py`

To retrain, download the [UCI SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection), put the `SMSSpamCollection` file in `data/` and run `python train.py`.

## Limitations
- The dataset is old and mostly English, so newer scams can be missed.
- Links are not opened or checked. Messages with an http or www link are never shown as "Likely not spam".
## link of the app
https://spam-classifier-hxjyzytjpgyp9q2aycuwrb.streamlit.app/