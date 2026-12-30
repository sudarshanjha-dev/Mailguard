import joblib
import pandas as pd
import streamlit as st

from common import link_with_request, stats

st.set_page_config(page_title="MailGuard", page_icon="📮", layout="wide")


@st.cache_resource
def load():
    return joblib.load("model.joblib")


bundle = load()
SAMPLES = {
    "Parcel fee scam": "Your parcel is held. Pay the fee at http://post-redeliver.co today.",
    "Prize message": "Free entry to win cash! Text WIN to 87121 now",
    "Lunch plan": "Are we still on for lunch tomorrow?",
}

with st.sidebar:
    st.header("How it was tested")
    m = bundle["metrics"]
    a, b = st.columns(2)
    a.metric("Precision", f"{m['precision']:.1%}")
    b.metric("Recall", f"{m['recall']:.1%}")
    st.caption(f"{bundle['name']} on {m['test_messages']} test messages. Training data is SMS.")
    names = list(bundle["all"])
    choice = st.selectbox("Model", names, index=names.index(bundle["name"]))

st.title("📮 MailGuard")
st.write("Check whether a message looks like spam or a scam.")

for col, (label, sample) in zip(st.columns(len(SAMPLES)), SAMPLES.items()):
    if col.button(label, use_container_width=True):
        st.session_state.text = sample

text = st.text_area("Message", key="text", height=140)

if st.button("Check message", type="primary"):
    if not text.strip():
        st.warning("Paste a message first.")
        st.stop()
    pipe, cutoff = bundle["all"][choice]
    p = float(pipe.predict_proba([text])[0, 1])
    left, right = st.columns(2)
    with left:
        if p >= cutoff:
            st.error("Spam. Don't click links or reply.")
        elif link_with_request(text):
            st.warning("Suspicious. It has a link and asks you to act. Check the sender first.")
        else:
            st.success("Looks legitimate.")
        st.progress(p, text=f"Spam score: {p:.0%} (flagged from {cutoff:.0%})")
        rows = []
        for name, (other, c) in bundle["all"].items():
            q = float(other.predict_proba([text])[0, 1])
            rows.append({"Model": name, "Spam score": f"{q:.0%}", "Verdict": "Spam" if q >= c else "Not spam"})
        st.subheader("What each model says")
        st.dataframe(pd.DataFrame(rows), hide_index=True)
    with right:
        st.subheader("Message signals")
        st.dataframe(pd.DataFrame(
            [(k, f"{v:.2f}" if isinstance(v, float) else str(v)) for k, v in stats(text).items()],
            columns=["Signal", "Value"]), hide_index=True)

with st.expander("Model comparison (validation data)"):
    st.dataframe(pd.DataFrame(bundle["comparison"]), hide_index=True)
    st.image("reports/model_comparison.png")
