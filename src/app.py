
import streamlit as st

st.set_page_config(
    page_title="Nexus AI | Knowledge Assistant",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif !important;
}

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {
    background: #080D19 !important;
    color: #F1F5F9 !important;
}

header[data-testid="stHeader"] {
    background: #080D19 !important;
}

[data-testid="stToolbar"] {
    background: transparent !important;
}

[data-testid="stDecoration"] {
    display: none !important;
}

.main .block-container {
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 5rem;
}

[data-testid="stSidebar"] {
    background: #0D1424 !important;
    border-right: 1px solid #26344D !important;
}

[data-testid="stSidebar"] * {
    color: #CBD5E1;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #F8FAFC !important;
}

[data-testid="stSidebar"] .brand {
    color: #FFFFFF !important;
}

.stMarkdown,
.stMarkdown p,
.stMarkdown li,
.stMarkdown label {
    color: #DCE6F5;
}

h1, h2, h3, h4 {
    color: #F8FAFC !important;
}

.subtitle {
    color: #94A3B8 !important;
    font-size: 13px;
}

.section-title {
    color: #F8FAFC !important;
    font-size: 17px;
    font-weight: 700;
    margin: 30px 0 12px 0;
}

.panel {
    background: linear-gradient(145deg, #14213A, #10192B);
    border: 1px solid #293B58;
    padding: 22px;
    border-radius: 16px;
    min-height: 115px;
}

.panel-title {
    color: #A8B8D0 !important;
    font-size: 12px;
}

.panel-value {
    color: #F8FAFC !important;
    font-size: 25px;
    font-weight: 700;
    margin-top: 10px;
}

.hero {
    text-align: center;
    padding: 65px 20px 30px;
}

.hero h1 {
    color: #F8FAFC !important;
    font-size: 38px;
    font-weight: 800;
}

.hero p {
    color: #A8B8D0 !important;
}

div.stButton > button {
    background: #14223A !important;
    color: #F1F5F9 !important;
    border: 1px solid #314664 !important;
    border-radius: 12px !important;
    min-height: 58px;
    transition: all 0.2s ease;
}

div.stButton > button p {
    color: #F1F5F9 !important;
}

div.stButton > button:hover {
    background: #1C3455 !important;
    border-color: #38BDF8 !important;
    color: #FFFFFF !important;
    transform: translateY(-2px);
}

[data-testid="stChatMessage"] {
    background: #111C30 !important;
    border: 1px solid #263852 !important;
    border-radius: 16px !important;
    padding: 16px !important;
    margin-bottom: 14px !important;
}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] strong {
    color: #E2EAF5 !important;
}

[data-testid="stBottom"] {
    background: #080D19 !important;
}

[data-testid="stBottom"] > div {
    background: #080D19 !important;
}

[data-testid="stChatInput"] {
    background: #111C30 !important;
    border: 1px solid #3B5275 !important;
    border-radius: 16px !important;
}

[data-testid="stChatInput"] textarea {
    color: #F8FAFC !important;
    -webkit-text-fill-color: #F8FAFC !important;
    caret-color: #38BDF8 !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #94A3B8 !important;
    -webkit-text-fill-color: #94A3B8 !important;
}

[data-testid="stChatInput"] button {
    color: #38BDF8 !important;
}

hr {
    border-color: #26344D !important;
}

.status {
    background: #10251F;
    border: 1px solid #205B45;
    color: #4ADE80 !important;
    padding: 7px 12px;
    border-radius: 20px;
    font-size: 12px;
}

footer {
    visibility: hidden;
}

@media (max-width: 768px) {
    .hero {
        padding: 35px 10px 20px;
    }

    .hero h1 {
        font-size: 27px;
    }

    .main .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }
}
</style>
""", unsafe_allow_html=True)


with st.sidebar:

    st.markdown(
        '<div class="brand">✦ Nexus<span>AI</span></div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">Enterprise Knowledge Assistant</p>',
        unsafe_allow_html=True
    )

    st.divider()

    if st.button("＋  New conversation", use_container_width=True):
        st.session_state.messages = []

    st.markdown("### WORKSPACE")

    st.markdown("📚  Knowledge Base")
    st.markdown("🤖  AI Agents")
    st.markdown("⚙️  Settings")

    st.divider()

    st.markdown("### SYSTEM STATUS")

    st.markdown(
        '<p class="status">● Interface Online</p>',
        unsafe_allow_html=True
    )

    st.caption("Gemini and MCP connection will be integrated next.")


col1, col2 = st.columns([4, 1])

with col1:
    st.markdown("### Knowledge Workspace")
    st.markdown(
        '<p class="subtitle">Your intelligent enterprise knowledge companion.</p>',
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        '<div style="text-align:right;padding-top:12px;">'
        '<span class="status">● UI Online</span></div>',
        unsafe_allow_html=True
    )


c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("""
    <div class="panel">
        <div class="panel-title">KNOWLEDGE DOCUMENTS</div>
        <div class="panel-value">03</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="panel">
        <div class="panel-title">AI AGENTS</div>
        <div class="panel-value">03</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="panel">
        <div class="panel-title">SEARCH ENGINE</div>
        <div class="panel-value">MCP</div>
    </div>
    """, unsafe_allow_html=True)


st.markdown("""
<div class="hero">
    <div class="hero-icon">✦</div>
    <h1>What would you like to know?</h1>
    <p>Explore your enterprise knowledge with intelligent AI agents.</p>
</div>
""", unsafe_allow_html=True)


st.markdown('<div class="section-title">Suggested questions</div>',
            unsafe_allow_html=True)

p1, p2 = st.columns(2)

with p1:
    if st.button("📘  Explain backend development standards",
                 use_container_width=True):
        st.session_state.prompt = "Explain our backend development standards."

    if st.button("🚀  Explain the deployment process",
                 use_container_width=True):
        st.session_state.prompt = "Explain our deployment process."

with p2:
    if st.button("🔐  What are our security guidelines?",
                 use_container_width=True):
        st.session_state.prompt = "Explain our security guidelines."

    if st.button("✅  List important deployment checks",
                 use_container_width=True):
        st.session_state.prompt = "List all important deployment checks."


if "messages" not in st.session_state:
    st.session_state.messages = []

if "prompt" not in st.session_state:
    st.session_state.prompt = ""


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


prompt = st.chat_input(
    "Ask anything about your enterprise knowledge..."
)

if st.session_state.prompt:
    prompt = st.session_state.prompt
    st.session_state.prompt = ""

if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        try:
            from assistant_service import ask_question

            with st.spinner(
                "Nexus AI is thinking... Planner → Executor → Critic"
            ):
                response = ask_question(prompt)

            answer = response["answer"]

            st.markdown(answer)

            with st.expander("View AI agent activity"):

                st.markdown("### Planner Agent")
                st.json(response["plan"])

                st.markdown("### Executor Agent")

                for index, result in enumerate(
                    response["results"], start=1
                ):
                    st.markdown(
                        f"**Task {index}: {result['purpose']}**"
                    )
                    st.code(result["output"])

                st.markdown("### Critic Agent")
                st.success("Final answer generated.")

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as error:

            st.error(
                f"Something went wrong while processing your question: {error}"
            )
