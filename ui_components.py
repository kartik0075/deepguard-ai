import streamlit as st
import time

def inject_trust_architecture_css():
    """
    Injects 2026 Trust Architecture CSS mapping True Dark aesthetics, 
    functional color logic, and fluid microanimations.
    """
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=Outfit:wght@400;500;700&display=swap');

    /* Global Trust Architecture Palette */
    :root {
        --deep-charcoal: #0F1115;
        --soft-charcoal: #1E222A;
        --glass-bg: rgba(30, 34, 42, 0.65);
        --unbleached-neutral: #F4F4F5;
        --sand-tone: #A1A1AA;
        --accent-teal: #0D9488;
        --accent-teal-glow: rgba(13, 148, 136, 0.3);
        --accent-green: #10B981;
        --accent-amber: #F59E0B;
        --accent-red: #EF4444;
        --border-muted: rgba(255, 255, 255, 0.08);
        --border-highlight: rgba(255, 255, 255, 0.15);
    }

    /* Base Architecture */
    .stApp {
        background-color: var(--deep-charcoal) !important;
        background-image: 
            radial-gradient(circle at 15% 50%, rgba(13, 148, 136, 0.03), transparent 25%),
            radial-gradient(circle at 85% 30%, rgba(16, 185, 129, 0.03), transparent 25%);
        color: var(--unbleached-neutral) !important;
        font-family: 'Inter', system-ui, sans-serif;
    }
    
    /* Smooth page load transition */
    .main .block-container {
        animation: fade-slide-up 0.8s cubic-bezier(0.16, 1, 0.3, 1) forwards;
    }
    
    @keyframes fade-slide-up {
        0% { opacity: 0; transform: translateY(15px); }
        100% { opacity: 1; transform: translateY(0); }
    }

    /* Hide extraneous components */
    footer { visibility: hidden; }
    .stApp > header { background-color: transparent !important; }

    /* Fluid Text & Typography */
    h1, h2, h3, h4, h5, h6 {
        font-family: 'Outfit', sans-serif;
        color: var(--unbleached-neutral) !important;
        letter-spacing: -0.02em;
        font-weight: 500;
    }
    
    p, span, div {
        color: var(--sand-tone) !important;
        line-height: 1.6;
    }
    
    strong { color: var(--unbleached-neutral) !important; font-weight: 600; }

    /* Functional Sidebar */
    [data-testid="stSidebar"] {
        background-color: rgba(20, 23, 28, 0.85) !important;
        backdrop-filter: blur(12px);
        border-right: 1px solid var(--border-muted);
    }

    /* High-End Card Structures - Glassmorphism */
    .trust-card {
        background-color: var(--glass-bg);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border: 1px solid var(--border-muted);
        border-top: 1px solid var(--border-highlight);
        border-radius: 12px;
        padding: 24px;
        margin-bottom: 24px;
        transition: all 0.3s cubic-bezier(0.2, 0.8, 0.2, 1);
        position: relative;
        overflow: hidden;
    }
    .trust-card::before {
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0; height: 1px;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.1), transparent);
        opacity: 0;
        transition: opacity 0.3s;
    }
    .trust-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 12px 32px rgba(0, 0, 0, 0.4), 0 0 0 1px var(--accent-teal-glow);
        background-color: rgba(30, 34, 42, 0.8);
    }
    .trust-card:hover::before {
        opacity: 1;
    }

    /* Micro-interactions for buttons */
    .stButton > button {
        background: linear-gradient(135deg, rgba(255,255,255,0.05), rgba(255,255,255,0.01));
        border: 1px solid var(--border-muted);
        border-radius: 8px;
        transition: all 0.2s;
        backdrop-filter: blur(4px);
    }
    .stButton > button:hover {
        border-color: var(--accent-teal);
        box-shadow: 0 0 12px var(--accent-teal-glow);
        transform: scale(1.02);
    }

    /* Skeleton Loading UI */
    .skeleton-box {
        background: linear-gradient(110deg, rgba(255,255,255,0.03) 8%, rgba(255,255,255,0.08) 18%, rgba(255,255,255,0.03) 33%);
        background-size: 200% 100%;
        animation: 1.5s glimmer infinite linear;
        border-radius: 6px;
        height: 24px;
        margin-bottom: 12px;
    }
    @keyframes glimmer {
        0% { background-position: -200% 0; }
        100% { background-position: 200% 0; }
    }

    /* Kinetic Typography Simulation */
    .kinetic-text {
        font-family: 'JetBrains Mono', monospace, sans-serif;
        color: var(--accent-teal);
        animation: text-glow 2s ease-in-out infinite;
        font-size: 0.9rem;
    }
    @keyframes text-glow {
        0%, 100% { text-shadow: 0 0 4px transparent; }
        50% { text-shadow: 0 0 8px var(--accent-teal-glow); }
    }

    /* Status Badges */
    .status-indicator {
        padding: 6px 14px;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        display: inline-flex;
        align-items: center;
        gap: 8px;
        backdrop-filter: blur(4px);
    }
    .status-safe { background: rgba(16, 185, 129, 0.1); color: var(--accent-green); border: 1px solid rgba(16, 185, 129, 0.2); }
    .status-warn { background: rgba(245, 158, 11, 0.1); color: var(--accent-amber); border: 1px solid rgba(245, 158, 11, 0.2); }
    .status-crit { background: rgba(239, 68, 68, 0.1); color: var(--accent-red); border: 1px solid rgba(239, 68, 68, 0.2); }
    
    /* Online Pulse Animation */
    .status-pulse-dot {
        width: 8px; height: 8px;
        border-radius: 50%;
        background-color: currentColor;
        position: relative;
    }
    .status-pulse-dot::after {
        content: '';
        position: absolute;
        top: -4px; left: -4px; right: -4px; bottom: -4px;
        border-radius: 50%;
        border: 2px solid currentColor;
        animation: pulse-ring 2s cubic-bezier(0.215, 0.61, 0.355, 1) infinite;
        opacity: 0;
    }
    @keyframes pulse-ring {
        0% { transform: scale(0.5); opacity: 0.8; }
        100% { transform: scale(1.5); opacity: 0; }
    }

    /* Custom Dividers */
    .trust-divider {
        height: 1px;
        background: linear-gradient(90deg, transparent, var(--border-muted), transparent);
        border: none;
        margin: 2rem 0;
    }

    /* Uploader Overrides */
    div[data-testid="stFileUploader"] > section {
        background-color: rgba(0,0,0,0.2) !important;
        border: 1px dashed var(--border-muted) !important;
        border-radius: 12px;
        transition: all 0.3s ease;
    }
    div[data-testid="stFileUploader"] > section:hover {
        border-color: var(--accent-teal) !important;
        background-color: rgba(13, 148, 136, 0.05) !important;
    }
    </style>
    """, unsafe_allow_html=True)


def render_metric_card(title, value, color_css_var=None, is_animated=True):
    """Renders a Trust Architecture metric card with hover elevation and animation."""
    value_style = f"color: var({color_css_var}) !important;" if color_css_var else "color: var(--unbleached-neutral) !important;"
    
    # Adding subtle intro animation via inline style delay if needed, 
    # but relying on CSS class `trust-card` for main effects.
    animation_class = "animated-counter" if is_animated else ""
    
    html = f"""
    <div class="trust-card {animation_class}" style="padding: 20px;">
        <div style="font-family: 'Outfit', sans-serif; font-size: 0.8rem; text-transform: uppercase; letter-spacing: 0.05em; color: var(--sand-tone); margin-bottom: 8px;">{title}</div>
        <div style="font-family: 'Outfit', sans-serif; font-size: 2.2rem; font-weight: 600; {value_style}">{value}</div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

def render_skeleton():
    """Renders a placeholder skeleton layout to replace heavy spinners."""
    html = """
    <div class="trust-card">
        <div class="skeleton-box" style="width: 40%;"></div>
        <div class="skeleton-box" style="width: 100%; height: 60px;"></div>
        <div class="skeleton-box" style="width: 60%;"></div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

def kinetic_terminal_animation(steps):
    """Kinetic typography loader."""
    ph = st.empty()
    for step in steps:
        ph.markdown(f'<div class="kinetic-text">[SYSTEM] {step}</div>', unsafe_allow_html=True)
        time.sleep(0.4)
    ph.empty()
