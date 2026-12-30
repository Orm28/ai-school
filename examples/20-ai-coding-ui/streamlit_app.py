import streamlit as st
import urllib.request,json
st.title("AI School — Smart Library")
q=st.text_input("Question")
if st.button("Ask"):
    try:
        req=urllib.request.Request("http://127.0.0.1:8000/ask",data=json.dumps({"question":q}).encode(),headers={"Content-Type":"application/json"},method="POST")
        with urllib.request.urlopen(req,timeout=5) as r: out=json.load(r)
        st.write(out["answer"])
        st.write(out.get("sources",[]))
    except Exception:
        st.error("Check that the local API is running and input is valid.")
