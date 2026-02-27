
import streamlit as st, requests

API = "http://localhost:8000"

st.title("Enterprise KMS")

status = None
try:
    status = requests.get(f"{API}/status").json()
    st.success(status)
except:
    st.warning("API not running")

q = st.text_input("Ask question")

if q:
    try:
        r = requests.get(f"{API}/query", params={"q": q}).json()
        st.write(r["response"])
    except:
        st.error("Backend not available")
