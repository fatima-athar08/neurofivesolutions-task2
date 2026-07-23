import streamlit as st
import streamlit.components.v1 as components
from groq import Groq
from datetime import datetime
import time

st.set_page_config(
    page_title="NovaBot — NeuroFive Support",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------------------------------
# Styling — Fixed Header & Independent Chat Scroll Container
# ---------------------------------------------------------------------------
st.markdown("""
    <style>
    /* 1. Global Reset & Hide Streamlit Headers/Footers */
    #MainMenu, footer, header, [data-testid="stHeader"] { 
        display: none !important; 
    }
    
    body {
        background-color: #070a14;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    }
    
    .stApp {
        background: radial-gradient(circle at 50% 0%, #151030 0%, #070a14 70%);
        background-attachment: fixed;
        color: #f1f5f9;
    }

    /* 2. Remove main container margins & top padding */
    .block-container {
        padding-top: 0rem !important;
        padding-bottom: 0rem !important;
        max-width: 900px;
    }

    /* 3. FIX: Sidebar Top Empty Space */
    section[data-testid="stSidebar"] {
        background: rgba(13, 19, 38, 0.85) !important;
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border-right: 1px solid rgba(123, 92, 255, 0.15) !important;
        min-width: 280px !important;
    }

    /* Remove default padding from sidebar inner container */
    section[data-testid="stSidebar"] > div:first-child {
        padding-top: 1rem !important;
    }

    section[data-testid="stSidebar"] [data-testid="stVerticalBlock"] {
        gap: 0.5rem !important;
        padding-top: 0rem !important;
    }

    .sb-logo {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 0px 6px 16px;
        position: relative;
        margin-bottom: 12px;
    }

    .sb-logo::after {
        content: "";
        position: absolute;
        bottom: 0;
        left: 0;
        right: 0;
        height: 1px;
        background: linear-gradient(90deg, rgba(123, 92, 255, 0.5), transparent);
    }

    .sb-logo-icon {
        width: 40px;
        height: 40px;
        border-radius: 12px;
        background: linear-gradient(135deg, #7b5cff, #9d6bff);
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 800;
        font-size: 18px;
        color: #ffffff;
        box-shadow: 0 0 15px rgba(123, 92, 255, 0.4);
    }

    .sb-title {
        font-weight: 700;
        font-size: 16px;
        color: #ffffff !important;
        margin: 0;
    }

    .sb-subtitle {
        font-size: 12px;
        color: #94a3b8 !important;
        margin: 0;
    }

    .sb-section-label {
        font-size: 11px;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: #64748b !important;
        margin: 16px 8px 6px;
        font-weight: 700;
    }

    .sb-empty {
        font-size: 12px;
        color: #475569 !important;
        padding: 6px 10px;
        font-style: italic;
    }

    section[data-testid="stSidebar"] div[data-testid="stVerticalBlock"] .stButton button {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.05);
        color: #cbd5e1 !important;
        text-align: left;
        font-size: 13.5px;
        border-radius: 14px;
        padding: 10px 14px;
        width: 100%;
        margin-bottom: 2px;
        transition: all 0.2s ease;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
        font-weight: 500;
    }

    section[data-testid="stSidebar"] .stButton button:hover {
        color: #ffffff !important;
        background: rgba(123, 92, 255, 0.12);
        border-color: rgba(123, 92, 255, 0.3);
        box-shadow: 0 0 12px rgba(123, 92, 255, 0.2);
    }

    .new-chat-btn button {
        background: linear-gradient(135deg, #7b5cff, #9d6bff) !important;
        color: white !important;
        font-weight: 600 !important;
        border: none !important;
        box-shadow: 0 4px 20px rgba(123, 92, 255, 0.35) !important;
        border-radius: 14px !important;
    }

    .sb-promo-card {
        background: linear-gradient(135deg, rgba(123, 92, 255, 0.12), rgba(157, 107, 255, 0.05));
        border: 1px solid rgba(123, 92, 255, 0.25);
        border-radius: 16px;
        padding: 14px;
        margin-top: 16px;
    }
    
    .sb-promo-title {
        font-size: 12.5px;
        font-weight: 700;
        color: #9d6bff;
        margin-bottom: 4px;
    }
    
    .sb-promo-desc {
        font-size: 11.5px;
        color: #94a3b8;
        line-height: 1.4;
    }

    .sb-footer {
        margin-top: 16px;
        padding-top: 12px;
        border-top: 1px solid rgba(255, 255, 255, 0.08);
    }

    .sb-user {
        display: flex;
        align-items: center;
        gap: 10px;
        padding: 4px;
    }

    .sb-avatar {
        width: 34px;
        height: 34px;
        border-radius: 50%;
        background: linear-gradient(135deg, #7b5cff, #9d6bff);
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 13px;
        font-weight: 700;
        color: white;
    }

    /* 4. FIX: Remove Black Outer Box Around Header */
    .topbar-wrapper {
        position: sticky;
        top: 0;
        z-index: 1000;
        background: transparent !important; /* Removed dark background */
        padding: 16px 0 8px 0;
        margin-bottom: 10px;
    }

    .topbar {
        background: rgba(16, 24, 44, 0.7);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border: 1px solid rgba(123, 92, 255, 0.2);
        border-radius: 20px;
        padding: 12px 20px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3), 0 0 15px rgba(123, 92, 255, 0.1);
    }

    .topbar-left {
        display: flex;
        align-items: center;
        gap: 14px;
    }

    .topbar-icon {
        width: 42px;
        height: 42px;
        border-radius: 14px;
        background: linear-gradient(135deg, #7b5cff, #9d6bff);
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 20px;
        color: white;
        box-shadow: 0 0 15px rgba(123, 92, 255, 0.4);
    }

    .topbar-title {
        font-weight: 700;
        font-size: 16.5px;
        margin: 0;
        color: #ffffff;
        display: flex;
        align-items: center;
        gap: 10px;
    }

    .topbar-status {
        font-size: 11.5px;
        color: #4ade80;
        display: inline-flex;
        align-items: center;
        gap: 5px;
        background: rgba(74, 222, 128, 0.1);
        padding: 2px 8px;
        border-radius: 12px;
        border: 1px solid rgba(74, 222, 128, 0.2);
    }

    .dot {
        width: 6px;
        height: 6px;
        border-radius: 50%;
        background: #4ade80;
        box-shadow: 0 0 8px #4ade80;
    }

    .model-pill {
        font-size: 12px;
        font-weight: 600;
        color: #9d6bff;
        background: rgba(123, 92, 255, 0.12);
        border: 1px solid rgba(123, 92, 255, 0.3);
        padding: 6px 14px;
        border-radius: 20px;
    }

    /* ---------------- Custom Chat Bubbles ---------------- */
    .msg-row {
        display: flex;
        margin-bottom: 22px;
    }

    .msg-row.user {
        justify-content: flex-end;
    }

    .msg-row.bot {
        justify-content: flex-start;
    }

    .bubble {
        max-width: 75%;
        padding: 14px 18px;
        border-radius: 20px;
        font-size: 14.5px;
        line-height: 1.6;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.25);
    }

    .bubble.user {
        background: linear-gradient(135deg, #7b5cff, #9d6bff);
        color: #ffffff;
        border-bottom-right-radius: 4px;
        box-shadow: 0 4px 20px rgba(123, 92, 255, 0.35);
    }

    .bubble.bot {
        background: rgba(16, 24, 44, 0.7);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        color: #e2e8f0;
        border-bottom-left-radius: 4px;
    }

    .msg-time {
        font-size: 10.5px;
        margin-top: 8px;
        display: block;
    }

    .bubble.user .msg-time {
        color: rgba(255, 255, 255, 0.7);
        text-align: right;
    }

    .bubble.bot .msg-time {
        color: #64748b;
    }

    .avatar-circle {
        width: 36px;
        height: 36px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 16px;
        flex-shrink: 0;
    }

    .avatar-circle.user {
        background: rgba(255, 255, 255, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.15);
        margin-left: 12px;
        order: 2;
    }

    .avatar-circle.bot {
        background: linear-gradient(135deg, #7b5cff, #9d6bff);
        margin-right: 12px;
        box-shadow: 0 0 12px rgba(123, 92, 255, 0.4);
    }

    /* ---------------- Chat Input Area ---------------- */
    div[data-testid="stChatInput"] {
        border: 1px solid rgba(123, 92, 255, 0.3) !important;
        border-radius: 24px !important;
        background: rgba(16, 24, 44, 0.9) !important;
        backdrop-filter: blur(16px) !important;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.5), 0 0 15px rgba(123, 92, 255, 0.2) !important;
        max-width: 800px;
        margin: 0 auto !important;
    }

    textarea {
        color: #f8fafc !important;
        font-size: 14.5px !important;
    }

    .footer-note {
        text-align: center;
        padding: 8px 0 16px;
        font-size: 11.5px;
        color: #64748b;
    }

    /* ---------------- Intro Card ---------------- */
    .intro-screen {
        text-align: center;
        padding: 50px 20px 40px;
        background: rgba(16, 24, 44, 0.4);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 24px;
        margin: 20px auto 20px;
        max-width: 650px;
    }

    .intro-icon {
        width: 64px;
        height: 64px;
        border-radius: 20px;
        margin: 0 auto 20px;
        background: linear-gradient(135deg, #7b5cff, #9d6bff);
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 30px;
        color: white;
        box-shadow: 0 0 25px rgba(123, 92, 255, 0.5);
    }

    .intro-screen h2 {
        font-size: 24px;
        font-weight: 700;
        color: #ffffff;
        margin: 0 0 10px;
    }

    .intro-screen p {
        font-size: 14px;
        color: #94a3b8;
        margin: 0;
    }
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Scroll JavaScript Helper
# ---------------------------------------------------------------------------
def scroll_to_bottom():
    components.html(
        """
        <script>
            function scrollToBottom() {
                var mainContainer = window.parent.document.querySelector('section.main');
                if (mainContainer) {
                    mainContainer.scrollTo({
                        top: mainContainer.scrollHeight,
                        behavior: 'smooth'
                    });
                }
            }
            // Trigger immediately and after DOM paint
            scrollToBottom();
            setTimeout(scrollToBottom, 100);
            setTimeout(scrollToBottom, 300);
        </script>
        """,
        height=0
    )

# ---------------------------------------------------------------------------
# Session State Setup
# ---------------------------------------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "saved_chats" not in st.session_state:
    st.session_state.saved_chats = []

def conversation_title(messages):
    for m in messages:
        if m["role"] == "user":
            return m["content"][:28] + ("..." if len(m["content"]) > 28 else "")
    return "Empty chat"

# ---------------------------------------------------------------------------
# Sidebar Layout
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown("""
    <div class="sb-logo">
        <div class="sb-logo-icon">✨</div>
        <div>
            <p class="sb-title">NovaBot</p>
            <p class="sb-subtitle">NeuroFive Support AI</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="new-chat-btn">', unsafe_allow_html=True)
    if st.button("＋  New Chat", use_container_width=True, key="new_chat_btn"):
        if st.session_state.messages:
            st.session_state.chat_history.insert(0, {
                "title": conversation_title(st.session_state.messages),
                "messages": st.session_state.messages,
            })
        st.session_state.messages = []
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

    if st.button("↺  Clear Chat", use_container_width=True, key="clear_chat_btn"):
        st.session_state.messages = []
        st.rerun()

    if st.session_state.messages and st.button("🔖  Save this chat", use_container_width=True, key="save_chat_btn"):
        st.session_state.saved_chats.insert(0, {
            "title": conversation_title(st.session_state.messages),
            "messages": list(st.session_state.messages),
        })
        st.toast("Chat saved!")

    st.markdown('<p class="sb-section-label">History</p>', unsafe_allow_html=True)
    if not st.session_state.chat_history:
        st.markdown('<p class="sb-empty">No past chats yet</p>', unsafe_allow_html=True)
    else:
        for i, convo in enumerate(st.session_state.chat_history[:8]):
            if st.button(f"💬  {convo['title']}", key=f"hist_{i}", use_container_width=True):
                st.session_state.messages = convo["messages"]
                st.rerun()

    st.markdown('<p class="sb-section-label">Saved Chats</p>', unsafe_allow_html=True)
    if not st.session_state.saved_chats:
        st.markdown('<p class="sb-empty">Nothing saved yet</p>', unsafe_allow_html=True)
    else:
        for i, convo in enumerate(st.session_state.saved_chats[:8]):
            if st.button(f"★  {convo['title']}", key=f"saved_{i}", use_container_width=True):
                st.session_state.messages = convo["messages"]
                st.rerun()

    st.markdown("""
    <div class="sb-promo-card">
        <div class="sb-promo-title">⚡ NeuroFive Intelligence</div>
        <div class="sb-promo-desc">Powered by Groq Llama 3.3 for high-speed technical support.</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="sb-footer">
        <div class="sb-user">
            <div class="sb-avatar">FA</div>
            <div>
                <div style="font-weight:600; color:#ffffff; font-size:13.5px;">Fatima Athar</div>
                <div style="color:#94a3b8; font-size:11.5px;">Internship Build</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Fixed Header (Pinned at Top)
# ---------------------------------------------------------------------------
st.markdown("""
<div class="topbar-wrapper">
    <div class="topbar">
        <div class="topbar-left">
            <div class="topbar-icon">✨</div>
            <div>
                <div class="topbar-title">
                    NovaBot 
                    <span class="topbar-status"><span class="dot"></span> Online</span>
                </div>
                <p style="font-size:12.5px; color:#94a3b8; margin:2px 0 0;">Your NeuroFive Solutions support assistant</p>
            </div>
        </div>
        <div class="model-pill">✨ Llama 3.3 70B</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Chat Display
# ---------------------------------------------------------------------------
client = Groq(api_key=st.secrets["GROQ_API_KEY"])

system_prompt = """You are NovaBot, a friendly and knowledgeable customer support assistant for NeuroFive Solutions, an AI/tech company.

Rules:
- Always stay in character as NovaBot.
- Be warm, professional, and concise (2-4 sentences per reply).
- If asked about topics unrelated to NeuroFive Solutions or tech support, politely redirect the user back to how you can help.
- If asked whether you are human, say you are NovaBot, an AI assistant.
"""

def render_message(role, content, time_str):
    if role == "user":
        st.markdown(f"""
        <div class="msg-row user">
            <div class="bubble user">{content}<span class="msg-time">{time_str}</span></div>
            <div class="avatar-circle user">👤</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="msg-row bot">
            <div class="avatar-circle bot">✨</div>
            <div class="bubble bot">{content}<span class="msg-time">{time_str}</span></div>
        </div>
        """, unsafe_allow_html=True)

if not st.session_state.messages:
    st.markdown("""
    <div class="intro-screen">
        <div class="intro-icon">✨</div>
        <h2>Hi, I'm NovaBot 👋</h2>
        <p>Your NeuroFive Solutions intelligent assistant — ask me anything about our services or technical support to get started.</p>
    </div>
    """, unsafe_allow_html=True)

# Render past message history
for msg in st.session_state.messages:
    render_message(msg["role"], msg["content"], msg["time"])

# ---------------------------------------------------------------------------
# Chat Input & Streaming Logic
# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# Chat Input & Streaming Logic
# ---------------------------------------------------------------------------
user_input = st.chat_input("Ask NovaBot something...")

if user_input:
    now = datetime.now().strftime("%I:%M %p")
    
    # 1. Store user message and render immediately
    st.session_state.messages.append({"role": "user", "content": user_input, "time": now})
    render_message("user", user_input, now)
    scroll_to_bottom()
    
    # 2. Show thinking indicator
    with st.spinner("NovaBot is thinking..."):
        time.sleep(0.6)
        
        api_messages = [{"role": "system", "content": system_prompt}] + [
            {"role": m["role"], "content": m["content"]} for m in st.session_state.messages
        ]

        stream_response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=api_messages,
            stream=True
        )

    # 3. Stream response live
    bot_time = datetime.now().strftime("%I:%M %p")
    response_placeholder = st.empty()
    full_reply = ""

    for chunk in stream_response:
        delta = chunk.choices[0].delta.content
        if delta:
            full_reply += delta
            response_placeholder.markdown(f"""
            <div class="msg-row bot">
                <div class="avatar-circle bot">✨</div>
                <div class="bubble bot">{full_reply}<span class="msg-time">{bot_time}</span></div>
            </div>
            """, unsafe_allow_html=True)

    # 4. Save response to state
    st.session_state.messages.append({"role": "assistant", "content": full_reply, "time": bot_time})

# 5. Always force scroll at the end of the script run
scroll_to_bottom()
st.markdown("""
<div class="footer-note">
    NovaBot can make mistakes. Please verify important information. • ⚡ Powered by Groq AI
</div>
""", unsafe_allow_html=True)