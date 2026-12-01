import re
import joblib
import streamlit as st

model = joblib.load("model.joblib")

st.title("Spam Message Classifier")
message = st.text_area("Paste a message here")

if st.button("Check"):
    if message.strip():
        probability = model.predict_proba([message])[0][1]
        has_link = re.search(r"(https?://|www\.)\S+", message, re.IGNORECASE)

        if probability >= 0.7:
            st.error(f"Spam ({probability:.0%} spam probability)")
        elif probability >= 0.35 or has_link:
            st.warning(f"Suspicious, check carefully ({probability:.0%} spam probability)")
        else:
            st.success(f"Likely not spam ({probability:.0%} spam probability)")

        if has_link:
            st.info("This message contains a link. Don't open it unless you trust the sender.")
    else:
        st.warning("Please enter a message first.")