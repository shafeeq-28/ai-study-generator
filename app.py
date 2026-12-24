"""StudyForge AI – DAKH Generative AI internship project."""
import os
import copy
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

from study_service import DEFAULT_MODEL, LETTERS, StudyError, clean_topic, generate_pack, score_pack, export_pack
from sample_data import SAMPLE

load_dotenv(Path(__file__).with_name(".env"), override=False)
st.set_page_config(page_title="StudyForge AI | Study Notes & Quiz", page_icon="📚", layout="wide")

st.markdown("""
<style>
.block-container {max-width: 1230px; padding-top: 2.2rem; padding-bottom: 3rem;}
[data-testid="stHeader"] {background: rgba(6,14,30,.94);}
[data-testid="stAppViewContainer"] {background: radial-gradient(ellipse at 82% 0%, #162c45 0%, #0a1324 35%, #080f1d 75%);}
.hero {padding: 34px 36px; background: linear-gradient(112deg,#142a43 0%,#162841 55%,#203d57 100%);border:1px solid #365574;border-radius:23px;margin-bottom:24px;position:relative;overflow:hidden}
.hero:after {content:"";position:absolute;right:-100px;top:-155px;width:390px;height:390px;border:65px solid #6ef0cf0c;border-radius:50%;pointer-events:none}
.brand {color:#6aebcf;font-size:14px;font-weight:700;letter-spacing:2px;text-transform:uppercase}
.hero h1 {font-size: clamp(2.2rem, 4vw, 3.3rem);line-height:1.12;margin:11px 0;color:#f3f7ff;letter-spacing:-1.8px}
.hero p {font-size:1.04rem;color:#b3c8dd;max-width:695px;margin:8px 0 0;line-height:1.6}
.section-label {color:#6aebcf;font-size:13px;font-weight:700;letter-spacing:1.25px;text-transform:uppercase;margin-bottom:6px}
[data-testid="stVerticalBlockBorderWrapper"] {border-color:#2b425b !important;border-radius:16px !important;background:#0f1d30}
[data-testid="stMetric"] {background:#14273e;border:1px solid #2b425b;border-radius:13px;padding:15px;}
[data-testid="stMetricLabel"] p {font-size:14px}
.stButton>button[kind="primary"] {font-weight:700;background:#6aebcf;color:#10283a;border:0;min-height:46px;border-radius:10px}
.stButton>button[kind="primary"]:hover {background:#9af2dd;color:#10283a}
.stButton>button[kind="secondary"], .stDownloadButton button {border-radius:10px;border:1px solid #395775;min-height:40px}
[data-testid="stSidebar"] {background:#0d1929;border-right:1px solid #263c52}
[data-testid="stSidebar"] h2 {font-size:1.3rem;color:#eef7ff}
[data-testid="stCaptionContainer"] {color:#a7bcd1}
.empty {padding:40px 24px;text-align:center;border:1px dashed #39536e;border-radius:16px;background:#101e31;color:#bdd0e6}
.empty h2 {color:#f4f8ff;font-size:1.55rem;margin:8px 0}
.empty p {color:#a8bfd5;line-height:1.65;margin:8px 0}
.foot {color:#91a8bf;font-size:13px;border-top:1px solid #243a51;margin-top:24px;padding-top:16px}
</style>
""", unsafe_allow_html=True)

def configured_key():
    # Streamlit Cloud root-level secrets are exposed as environment variables.
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if key:
        return key
    try:
        return str(st.secrets.get("GROQ_API_KEY", "")).strip()
    except Exception:
        return ""

model = os.environ.get("GROQ_MODEL", DEFAULT_MODEL).strip() or DEFAULT_MODEL
server_key = configured_key()
if "pack" not in st.session_state:
    st.session_state.update(pack=None, source="", revision=0, submitted=False, quiz_score=None)

with st.sidebar:
    st.markdown("## 📚 StudyForge AI")
    st.caption("AI-powered study workspace")
    st.divider()
    st.markdown("### AI connection")
    if server_key:
        st.success("Groq configured")
    else:
        st.info("Enter your own key for live generation.")
    # A temporary password input is handy for public deployments where each student
    # uses their own Groq account. It is never placed in a download or logged.
    user_key = st.text_input("Groq API key (optional)", type="password",
                             help="Used for this session only. Never included in downloaded notes.",
                             placeholder="gsk_…") if not server_key else ""
    if not server_key:
        st.link_button("Get an API key", "https://console.groq.com/keys", width="stretch")
    st.caption("Model: " + model)
    st.divider()
    st.markdown("### How to use")
    st.markdown("1. Enter a topic and choose a level.\n2. Generate concise study notes.\n3. Attempt the five questions.\n4. Check your answers and download.")
    st.divider()
    st.caption("DAKH EDU SOLUTIONS · Generative AI internship")

st.markdown("""
<div class="hero">
  <div class="brand">StudyForge AI</div>
  <h1>Turn any topic into a<br>study session.</h1>
  <p>Understand the essentials, practise five questions and check your knowledge — all in one workspace.</p>
</div>
""", unsafe_allow_html=True)

left, right = st.columns([1, 1.68], gap="large")
with left:
    with st.container(border=True):
        st.markdown('<div class="section-label">Create a study pack</div>', unsafe_allow_html=True)
        st.subheader("What will you study?")
        with st.form("study_form", clear_on_submit=False):
            topic = st.text_input("Study topic", placeholder="e.g. Artificial Intelligence", max_chars=160)
            difficulty = st.selectbox("Difficulty", ["Beginner", "Intermediate", "Advanced"])
            language = st.selectbox("Language", ["English", "Tamil", "Hindi"])
            generate = st.form_submit_button("Generate study notes & quiz", type="primary", width="stretch")
        st.caption("Your topic is sent to Groq when you generate. Avoid personal or sensitive information.")
        st.divider()
        sample = st.button("Explore the example", width="stretch")
        st.caption("Explore a reviewed Artificial Intelligence study pack.")
    st.markdown("##### Quick study format")
    a, b = st.columns(2)
    a.metric("Questions", "5")
    b.metric("Options / question", "4")

with right:
    if generate:
        try:
            topic = clean_topic(topic)
            key = server_key or user_key.strip()
            with st.spinner("Creating your study notes and quiz…"):
                pack = generate_pack(topic, difficulty, language, key, model)
            st.session_state.update(pack=pack, source=f"Generated by Groq · {difficulty} · {language}",
                                    revision=st.session_state.revision+1, submitted=False, quiz_score=None)
        except StudyError as exc:
            st.error(str(exc))
    if sample:
        st.session_state.update(pack=copy.deepcopy(SAMPLE), source="Reviewed sample · not AI-generated live",
                                revision=st.session_state.revision+1, submitted=False, quiz_score=None)
    pack = st.session_state.pack
    if not pack:
        st.markdown("""
        <div class="empty"><div style="font-size:42px">📖</div>
        <h2>Your study workspace awaits</h2>
        <p>Generate your own study pack or explore the example. Your notes, quiz and answer key will appear here.</p>
        </div>""", unsafe_allow_html=True)
    else:
        st.markdown('<div class="section-label">Your study pack</div>', unsafe_allow_html=True)
        st.subheader(pack["topic"])
        st.caption(st.session_state.source)
        note_tab, quiz_tab, key_tab = st.tabs(["Study notes", "Practice quiz", "Answer key"])
        with note_tab:
            with st.container(border=True):
                st.markdown("#### Overview")
                st.write(pack["summary"])
                st.markdown("#### Key points")
                for p in pack["key_points"]:
                    st.write("• " + p)
        with quiz_tab:
            with st.form(f"quiz_form_{st.session_state.revision}"):
                answers = []
                for i, q in enumerate(pack["questions"]):
                    st.markdown(f"**{i+1}. {q['question']}**")
                    answer = st.radio(f"Answer {i+1}", list(range(4)), index=None,
                                      format_func=lambda j, q=q: f"{LETTERS[j]}. {q['options'][j]}",
                                      key=f"q_{st.session_state.revision}_{i}", label_visibility="collapsed")
                    answers.append(answer)
                    st.divider()
                submit = st.form_submit_button("Check my answers", type="primary", width="stretch")
            if submit:
                if any(a is None for a in answers):
                    st.warning("Answer all five questions before checking your score.")
                else:
                    st.session_state.submitted = True
                    st.session_state.quiz_score = score_pack(pack, answers)
            if st.session_state.submitted:
                score = st.session_state.quiz_score
                st.success(f"Your score: {score}/5 ({score*20}%). Review the answer key.")
                st.progress(score/5)
        with key_tab:
            st.caption("Review your answers after taking the quiz.")
            for i, q in enumerate(pack["questions"], 1):
                idx = q["answer_index"]
                with st.container(border=True):
                    st.markdown(f"**{i}. {q['question']}**")
                    st.success(f"{LETTERS[idx]}. {q['options'][idx]}")
                    st.write(q["explanation"])
        st.download_button("Download study pack (.md)", export_pack(pack, st.session_state.source),
                           file_name="study-pack.md", mime="text/markdown", width="stretch")
        st.caption("AI can make mistakes. Verify generated notes and answers with trusted course material.")

st.markdown('<div class="foot">StudyForge AI · Python, Streamlit & Groq · Educational use</div>', unsafe_allow_html=True)
