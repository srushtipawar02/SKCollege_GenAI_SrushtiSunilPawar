import streamlit as st
from app.rag_pipeline import InsuranceRAG
from app.utils import validate_pdf, escape_source_text
from app.prompts import build_answer_prompt, build_summary_prompt

st.set_page_config(page_title="InsureAI | Policy Assistant", page_icon="🛡️", layout="wide")

st.markdown("""
<style>
:root { --navy:#10243a; --teal:#0f9d9a; }
.block-container {padding-top: 1.6rem; padding-bottom: 2rem; max-width: 1250px;}
[data-testid="stSidebar"] {background: #f4f7fb;}
.hero {background:linear-gradient(115deg,#10243a,#174b63);padding:1.35rem 1.6rem;border-radius:18px;color:white;margin-bottom:1.2rem;}
.hero h1 {color:white;margin:0;font-size:2rem;}
.hero p {color:#d9e9f0;margin:.35rem 0 0 0;}
.metric-card {background:#f4f8fb;border:1px solid #e4edf2;border-radius:14px;padding:14px;}
.source-card {background:#f7fafc;border-left:4px solid #0f9d9a;padding:10px 14px;border-radius:8px;margin:8px 0;}
.small-muted {color:#667788;font-size:.88rem;}
.stButton>button {border-radius:10px;}
</style>
""", unsafe_allow_html=True)

if "rag" not in st.session_state:
    st.session_state.rag = None
if "chat" not in st.session_state:
    st.session_state.chat = []
if "policy_name" not in st.session_state:
    st.session_state.policy_name = ""

with st.sidebar:
    st.markdown("## 🛡️ InsureAI")
    st.caption("Understand your insurance policy with document-grounded answers.")
    st.divider()
    st.markdown("### Settings")
    language = st.selectbox("Answer language", ["English", "Marathi", "Simple English"])
    top_k = st.slider("Number of relevant passages", 2, 6, 4)
    st.caption("More passages can add context, but may include less relevant text. Very low-similarity matches are filtered out.")
    st.divider()
    st.markdown("### Local AI setup")
    st.code("ollama pull llama3.2\nollama serve", language="bash")
    st.caption("Keep Ollama running in the background.")

st.markdown("""
<div class="hero">
  <h1>InsureAI</h1>
  <p>Smart Insurance Document Assistant · Ask questions and get answers grounded in your policy PDF.</p>
</div>
""", unsafe_allow_html=True)

left, right = st.columns([1.05, 1.95], gap="large")
with left:
    st.subheader("1. Upload policy")
    uploaded = st.file_uploader("Choose an insurance policy PDF", type=["pdf"])
    if uploaded:
        valid, message = validate_pdf(uploaded)
        st.info(message)
        if st.button("Process policy", type="primary", use_container_width=True):
            if not valid:
                st.error("Please upload a valid PDF.")
            else:
                with st.spinner("Reading PDF, splitting text and creating searchable vectors..."):
                    try:
                        rag = InsuranceRAG()
                        rag.ingest(uploaded.getvalue())
                        st.session_state.rag = rag
                        st.session_state.policy_name = uploaded.name
                        st.session_state.chat = []
                        st.success("Policy processed successfully.")
                    except Exception as e:
                        st.error(f"Could not process the PDF: {e}")
                        st.caption("Check the setup guide and try again.")
    if st.session_state.rag:
        st.markdown(f"**Current document:** {st.session_state.policy_name}")
        st.markdown(f"<div class='metric-card'><b>{st.session_state.rag.page_count}</b><br><span class='small-muted'>Pages processed</span></div>", unsafe_allow_html=True)
        st.markdown(f"<div class='metric-card'><b>{len(st.session_state.rag.chunks)}</b><br><span class='small-muted'>Text chunks indexed</span></div>", unsafe_allow_html=True)
        if st.button("Clear current document", use_container_width=True):
            st.session_state.rag = None
            st.session_state.policy_name = ""
            st.session_state.chat = []
            st.rerun()

with right:
    st.subheader("2. Ask your policy")
    if not st.session_state.rag:
        st.info("Upload a policy PDF and select **Process policy** to begin.")
    else:
        examples = [
            "What are the main benefits covered?",
            "What is the waiting period?",
            "Which situations are excluded?",
            "What documents are needed for a claim?"
        ]
        st.markdown("**Try a question**")
        cols = st.columns(2)
        for i, q in enumerate(examples):
            if cols[i % 2].button(q, key=f"suggest_{i}", use_container_width=True):
                st.session_state.pending_question = q
        question = st.text_area("Your question", value=st.session_state.get("pending_question", ""), height=85,
                                placeholder="Example: Is hospitalisation covered?")
        ask = st.button("Ask InsureAI", type="primary", use_container_width=True)
        if ask and not question.strip():
            st.warning("Please enter a question first.")
        if ask and question.strip():
            with st.spinner("Finding relevant policy sections and preparing an answer..."):
                try:
                    passages = st.session_state.rag.retrieve(question, top_k=top_k)
                    prompt = build_answer_prompt(question, passages, language)
                    answer, mode = st.session_state.rag.generate(prompt)
                    st.session_state.chat.append({
                        "question": question.strip(), "answer": answer,
                        "sources": passages, "mode": mode
                    })
                    st.session_state.pending_question = ""
                except Exception as e:
                    st.error(f"Answer generation failed: {e}")
                    st.caption("Make sure Ollama is running and the llama3.2 model is installed.")
        if st.session_state.chat:
            latest = st.session_state.chat[-1]
            st.markdown("### Answer")
            st.markdown(latest["answer"])
            st.caption(f"Answer engine: {latest['mode']}")
            st.markdown("### Retrieved policy evidence")
            st.caption("Similarity filtering reduces unrelated matches, but it cannot guarantee a correct answer. Check the original page.")
            if latest["sources"]:
                for item in latest["sources"]:
                    st.markdown(
                        f"<div class='source-card'><b>Page {item['page']}</b><br>{escape_source_text(item['text'])}</div>",
                        unsafe_allow_html=True
                    )
            else:
                st.warning("No sufficiently relevant passages were retrieved. Treat the answer as not found.")
            with st.expander("View conversation history"):
                for entry in reversed(st.session_state.chat):
                    st.markdown(f"**You:** {entry['question']}")
                    st.markdown(f"**InsureAI:** {entry['answer']}")
                    st.divider()
            if st.button("Generate policy summary"):
                with st.spinner("Preparing summary from retrieved policy sections..."):
                    summary_passages = st.session_state.rag.retrieve(
                        "policy coverage benefits premium eligibility waiting period exclusions claim procedure", top_k=6
                    )
                    summary, mode = st.session_state.rag.generate(
                        build_summary_prompt(summary_passages, language)
                    )
                    st.session_state.policy_summary = summary
            if st.session_state.get("policy_summary"):
                st.markdown("### Policy summary")
                st.markdown(st.session_state.policy_summary)
                st.caption("Summary generated from retrieved passages. Verify important details in the original policy.")

st.divider()
st.caption("InsureAI is an educational document assistant, not an insurance, legal or financial adviser. Always verify decisions with the insurer and the original policy.")
