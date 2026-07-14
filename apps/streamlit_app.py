from pathlib import Path

import streamlit as st

from google_fde_lab.factory import build_service

st.set_page_config(page_title="FDE Production Lab", layout="wide")
st.title("Google Cloud GenAI FDE I–IV: Offline Production Lab")
service = build_service(Path(__file__).resolve().parents[1] / "data/knowledge_base")
query = st.text_area(
    "Customer or incident question", "How do we evaluate a production GenAI release?"
)
group = st.selectbox("Synthetic access group", ["all", "security"])
if st.button("Run"):
    response = service.answer(query, frozenset({group}))
    st.error(response.answer) if response.blocked else st.success(response.answer)
    st.json(
        {
            "citations": [c.__dict__ for c in response.citations],
            "trace_id": response.trace_id,
            "estimated_cost_usd": response.estimated_cost_usd,
        }
    )
