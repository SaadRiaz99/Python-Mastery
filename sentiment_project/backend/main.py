import streamlit as st
import requests

st.title("AI Sentiment Analyzer")

if st.button("Analyze"):

    if text:

        payload = {
            "text": text
        }

        response = requests.post(
            "http://127.0.0.1:8000/analyze",
            json=payload
        )

        if response.status_code == 200:

            result = response.json()

            st.write("Your Text:", result["input_text"])

            st.success(
                f"Sentiment: {result['sentiment']}"
            )

            st.info(f"Status: {result['status']}")

        else:
            st.error("Backend error!")

    else:
        st.warning("Please enter text")