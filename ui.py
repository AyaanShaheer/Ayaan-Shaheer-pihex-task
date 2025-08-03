import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/ask"

st.set_page_config(page_title="PiHex KB Assistant", page_icon="🤖", layout="centered")

st.title("PiHex Labs  –  Knowledge Assistant")
st.markdown("Ask anything about API policies, pricing, security, or support.")

with st.form("ask_form", clear_on_submit=True):
    question = st.text_input("Your question:", placeholder="e.g. What happens on 429?")
    submitted = st.form_submit_button("Ask", type="primary")

if submitted and question.strip():
    with st.spinner("Thinking …"):
        resp = requests.post(API_URL, json={"question": question.strip()}, timeout=10)
    if resp.status_code == 200:
        data = resp.json()
        st.success("Answer received!")
        st.markdown(f"**Answer:** {data['answer']}")
        st.progress(data["confidence"])
        st.caption(f"Confidence: {data['confidence']:.0%}")
        st.write(f"Category: `{data['category']}`")
        if data["sources"]:
            st.write("**Sources:**")
            for s in data["sources"]:
                st.caption(f"- {s['doc']}  \n*{s['snippet']}*")
    else:
        st.error("Something went wrong — please try again.")