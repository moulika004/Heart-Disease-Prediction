"""Custom CSS, glassmorphism components, and animated medical SVG visuals."""

from __future__ import annotations

DISCLAIMER_TEXT = (
    "This application is an educational machine learning project and is not a "
    "medical diagnostic tool. Its predictions are not clinically validated. "
    "Consult a qualified healthcare professional for medical assessment."
)


def get_custom_css() -> str:
    """Return the complete CSS stylesheet for the dark navy/blue glassmorphism theme."""
    return """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');

:root {
    --bg-deep: #050b18;
    --bg-navy: #0a162e;
    --bg-blue: #0f254a;
    --glass-bg: rgba(15, 31, 61, 0.56);
    --glass-bg-strong: rgba(17, 36, 72, 0.78);
    --glass-border: rgba(96, 165, 250, 0.22);
    --glass-border-hover: rgba(56, 189, 248, 0.5);
    --accent-cyan: #38bdf8;
    --accent-blue: #3b82f6;
    --accent-indigo: #6366f1;
    --accent-emerald: #10b981;
    --accent-amber: #f59e0b;
    --accent-rose: #f43f5e;
    --text-primary: #f1f5f9;
    --text-secondary: #94a3b8;
    --text-muted: #64748b;
}

/* Global App Background & Typography */
html, body, [class*="css"], .stApp {
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif !important;
    color: var(--text-primary);
}

.stApp {
    background:
        radial-gradient(circle at 12% 18%, rgba(56, 189, 248, 0.14) 0%, transparent 38%),
        radial-gradient(circle at 88% 15%, rgba(99, 102, 241, 0.14) 0%, transparent 42%),
        radial-gradient(circle at 50% 88%, rgba(37, 99, 235, 0.12) 0%, transparent 45%),
        linear-gradient(145deg, var(--bg-deep) 0%, var(--bg-navy) 52%, var(--bg-blue) 100%) !important;
    background-attachment: fixed !important;
}

/* Hide default Streamlit chrome clutter */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header[data-testid="stHeader"] {
    background: transparent !important;
}

.block-container {
    padding-top: 1.5rem !important;
    padding-bottom: 3rem !important;
    max-width: 1200px !important;
}

/* Keyframe Animations */
@keyframes fadeSlideUp {
    from {
        opacity: 0;
        transform: translateY(14px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes pulseHeartbeat {
    0%, 100% {
        transform: scale(1);
        filter: drop-shadow(0 0 12px rgba(56, 189, 248, 0.45));
    }
    18% {
        transform: scale(1.08);
        filter: drop-shadow(0 0 22px rgba(56, 189, 248, 0.85));
    }
    32% {
        transform: scale(0.98);
    }
    48% {
        transform: scale(1.05);
        filter: drop-shadow(0 0 18px rgba(99, 102, 241, 0.75));
    }
}

@keyframes ecgDraw {
    0% {
        stroke-dashoffset: 420;
    }
    100% {
        stroke-dashoffset: 0;
    }
}

@keyframes floatSlow {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-6px); }
}

.animate-in {
    animation: fadeSlideUp 0.55s cubic-bezier(0.22, 1, 0.36, 1) both;
}

/* Glassmorphism Cards */
.glass-card {
    background: var(--glass-bg);
    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);
    border: 1px solid var(--glass-border);
    border-radius: 20px;
    padding: 1.65rem;
    box-shadow: 0 12px 36px rgba(2, 8, 23, 0.45);
    transition: transform 0.28s ease, border-color 0.28s ease, box-shadow 0.28s ease;
    animation: fadeSlideUp 0.5s cubic-bezier(0.22, 1, 0.36, 1) both;
}

.glass-card:hover {
    transform: translateY(-3px);
    border-color: var(--glass-border-hover);
    box-shadow: 0 18px 44px rgba(14, 165, 233, 0.16);
}

.hero-card {
    background: linear-gradient(135deg, rgba(15, 35, 72, 0.72), rgba(10, 22, 48, 0.82));
    backdrop-filter: blur(22px);
    -webkit-backdrop-filter: blur(22px);
    border: 1px solid rgba(56, 189, 248, 0.28);
    border-radius: 26px;
    padding: 2.5rem 2.25rem;
    box-shadow: 0 20px 60px rgba(2, 8, 23, 0.6), inset 0 1px 0 rgba(255, 255, 255, 0.08);
    animation: fadeSlideUp 0.55s cubic-bezier(0.22, 1, 0.36, 1) both;
}

/* Typography & Badges */
.brand-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 1rem;
    margin-bottom: 1rem;
}

.brand-title {
    font-size: 1.35rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    background: linear-gradient(90deg, #f8fafc, #7dd3fc);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.status-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    padding: 0.4rem 0.9rem;
    border-radius: 999px;
    font-size: 0.8rem;
    font-weight: 600;
    letter-spacing: 0.01em;
    border: 1px solid rgba(255, 255, 255, 0.12);
    background: rgba(15, 31, 61, 0.75);
}

.status-pill.ready {
    color: #6ee7b7;
    border-color: rgba(16, 185, 129, 0.35);
    background: rgba(16, 185, 129, 0.12);
}

.status-pill.missing {
    color: #fcd34d;
    border-color: rgba(245, 158, 11, 0.4);
    background: rgba(245, 158, 11, 0.12);
}

.hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    padding: 0.38rem 0.9rem;
    border-radius: 999px;
    background: rgba(56, 189, 248, 0.12);
    border: 1px solid rgba(56, 189, 248, 0.32);
    color: #7dd3fc;
    font-size: 0.78rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    margin-bottom: 1rem;
}

.hero-title {
    font-size: clamp(2rem, 4vw, 3.1rem);
    font-weight: 800;
    line-height: 1.12;
    letter-spacing: -0.03em;
    margin: 0 0 0.85rem 0;
    background: linear-gradient(120deg, #ffffff 15%, #93c5fd 60%, #38bdf8 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-subtitle {
    font-size: 1.05rem;
    line-height: 1.65;
    color: #cbd5e1;
    margin-bottom: 1.5rem;
}

.section-heading {
    font-size: 1.45rem;
    font-weight: 700;
    letter-spacing: -0.02em;
    color: #f8fafc;
    margin: 1.25rem 0 0.75rem 0;
}

.stat-value {
    font-size: 1.85rem;
    font-weight: 800;
    font-family: 'JetBrains Mono', monospace;
    background: linear-gradient(90deg, #38bdf8, #818cf8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    line-height: 1.2;
}

.stat-label {
    font-size: 0.82rem;
    font-weight: 600;
    color: var(--text-secondary);
    text-transform: uppercase;
    letter-spacing: 0.05em;
    margin-top: 0.3rem;
}

.stat-sub {
    font-size: 0.85rem;
    color: var(--text-muted);
    margin-top: 0.35rem;
}

/* Animated Navigation & Buttons */
div[data-testid="stHorizontalBlock"] .stButton > button {
    width: 100%;
    border-radius: 14px !important;
    font-weight: 600 !important;
    font-size: 0.92rem !important;
    padding: 0.62rem 1rem !important;
    transition: all 0.25s cubic-bezier(0.22, 1, 0.36, 1) !important;
    border: 1px solid rgba(96, 165, 250, 0.22) !important;
    background: rgba(15, 31, 61, 0.62) !important;
    color: #cbd5e1 !important;
}

div[data-testid="stHorizontalBlock"] .stButton > button:hover {
    transform: translateY(-2px) !important;
    border-color: rgba(56, 189, 248, 0.65) !important;
    color: #ffffff !important;
    box-shadow: 0 8px 24px rgba(56, 189, 248, 0.2) !important;
}

/* Primary Buttons */
.stButton > button[kind="primary"],
div[data-testid="stFormSubmitButton"] > button {
    background: linear-gradient(135deg, #2563eb 0%, #0ea5e9 100%) !important;
    color: #ffffff !important;
    border: 1px solid rgba(125, 211, 252, 0.45) !important;
    border-radius: 14px !important;
    font-weight: 700 !important;
    padding: 0.72rem 1.4rem !important;
    box-shadow: 0 10px 28px rgba(14, 165, 233, 0.32) !important;
    transition: all 0.25s cubic-bezier(0.22, 1, 0.36, 1) !important;
}

.stButton > button[kind="primary"]:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    transform: translateY(-2px) scale(1.01) !important;
    box-shadow: 0 14px 34px rgba(56, 189, 248, 0.45) !important;
    filter: brightness(1.08) !important;
}

/* Form Inputs */
div[data-baseweb="input"],
div[data-baseweb="select"] > div {
    background-color: rgba(10, 22, 46, 0.78) !important;
    border-color: rgba(96, 165, 250, 0.28) !important;
    border-radius: 12px !important;
    color: #f8fafc !important;
}

/* Feature Card inside Form */
.feature-hint {
    font-size: 0.78rem;
    color: #94a3b8;
    margin-top: -0.35rem;
    margin-bottom: 0.65rem;
}

/* Result Highlight Card */
.result-card {
    background: linear-gradient(145deg, rgba(17, 39, 79, 0.84), rgba(10, 24, 52, 0.9));
    border: 1px solid rgba(56, 189, 248, 0.4);
    border-radius: 22px;
    padding: 2rem;
    box-shadow: 0 18px 50px rgba(2, 8, 23, 0.6);
    animation: fadeSlideUp 0.45s cubic-bezier(0.22, 1, 0.36, 1) both;
}

.result-class-pill {
    display: inline-block;
    padding: 0.45rem 1.1rem;
    border-radius: 999px;
    font-family: 'JetBrains Mono', monospace;
    font-weight: 700;
    font-size: 1rem;
    margin-bottom: 0.75rem;
}

.result-class-0 {
    background: rgba(16, 185, 129, 0.16);
    border: 1px solid rgba(16, 185, 129, 0.45);
    color: #6ee7b7;
}

.result-class-1 {
    background: rgba(56, 189, 248, 0.16);
    border: 1px solid rgba(56, 189, 248, 0.45);
    color: #7dd3fc;
}

/* Disclaimer Banner */
.disclaimer-box {
    background: rgba(245, 158, 11, 0.08);
    border: 1px solid rgba(245, 158, 11, 0.35);
    border-left: 4px solid #f59e0b;
    border-radius: 14px;
    padding: 1rem 1.25rem;
    color: #fde68a;
    font-size: 0.9rem;
    line-height: 1.55;
    margin-top: 1.5rem;
}

/* Animated Heart Visual */
.heart-visual-wrap {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 1.25rem;
    background: radial-gradient(circle, rgba(56, 189, 248, 0.14) 0%, rgba(15, 31, 61, 0.35) 68%, transparent 100%);
    border-radius: 24px;
    border: 1px solid rgba(96, 165, 250, 0.18);
    animation: floatSlow 5s ease-in-out infinite;
}

.heart-svg {
    width: 120px;
    height: 120px;
    animation: pulseHeartbeat 2.2s ease-in-out infinite;
}

.ecg-line {
    stroke-dasharray: 420;
    stroke-dashoffset: 420;
    animation: ecgDraw 2.8s linear infinite;
}

/* Responsive adjustments */
@media (max-width: 768px) {
    .hero-card {
        padding: 1.5rem 1.25rem;
    }
    .glass-card {
        padding: 1.25rem;
    }
    .block-container {
        padding-left: 1rem !important;
        padding-right: 1rem !important;
    }
}
</style>
"""


def get_hero_heart_svg() -> str:
    """Return an animated medical heart + ECG SVG visual."""
    return """
<div class="heart-visual-wrap">
    <svg class="heart-svg" viewBox="0 0 128 128" fill="none" xmlns="http://www.w3.org/2000/svg">
        <defs>
            <linearGradient id="heartGrad" x1="16" y1="16" x2="112" y2="112" gradientUnits="userSpaceOnUse">
                <stop offset="0%" stop-color="#38bdf8"/>
                <stop offset="55%" stop-color="#3b82f6"/>
                <stop offset="100%" stop-color="#6366f1"/>
            </linearGradient>
        </defs>
        <circle cx="64" cy="64" r="56" stroke="rgba(56,189,248,0.22)" stroke-width="2" stroke-dasharray="6 6"/>
        <path d="M64 102C64 102 22 76 22 46.5C22 33.5 32 24 44.5 24C52.5 24 59.5 28.2 64 34.5C68.5 28.2 75.5 24 83.5 24C96 24 106 33.5 106 46.5C106 76 64 102 64 102Z"
              fill="url(#heartGrad)" fill-opacity="0.28" stroke="url(#heartGrad)" stroke-width="3.5" stroke-linejoin="round"/>
        <path class="ecg-line" d="M24 62 H46 L53 46 L61 78 L69 38 L76 68 L82 62 H104"
              stroke="#7dd3fc" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
    <div style="margin-top:0.75rem; font-size:0.82rem; color:#93c5fd; font-weight:600; letter-spacing:0.04em;">
        PIPELINE-DRIVEN ML INFERENCE
    </div>
</div>
"""


def render_disclaimer_html() -> str:
    """Return the styled disclaimer banner HTML."""
    return f"""
<div class="disclaimer-box">
    <strong>Educational Disclaimer:</strong> {DISCLAIMER_TEXT}
</div>
"""
