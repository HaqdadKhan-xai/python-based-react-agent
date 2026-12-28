import io
from contextlib import redirect_stdout

import streamlit as st

from agent import run_agent

st.set_page_config(page_title="Custom ReAct Engine")
st.title("Custom ReAct Engine")
st.caption("Pure Python | Thought -> Action -> Observation -> Reflection")
st.caption("Tools: Calculator | Weather (API) | Max Steps: 5")

query = st.text_input(
    "Sawal likho",
    placeholder="Lahore ka weather aur 25% of 800",
)

if st.button("Run") and query.strip():
    # Agent ka poora trace pakro taake web par bhi dikhe
    buffer = io.StringIO()
    with st.spinner("Agent soch raha hai..."):
        with redirect_stdout(buffer):
            answer = run_agent(query, verbose=True)

    st.subheader("Final Answer")
    st.success(answer)

    st.subheader("ReAct Trace")
    st.code(buffer.getvalue(), language="text")
