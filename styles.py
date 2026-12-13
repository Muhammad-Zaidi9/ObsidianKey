"""
ObsidianKey UI theme, CSS tokens, and HTML helper components for Streamlit.
"""
import html
import streamlit as st

STRENGTH_THEMES = {
    "Very Weak": {
        "color": "#EF4444",
        "bg": "rgba(239, 68, 68, 0.12)",
        "border": "rgba(239, 68, 68, 0.55)",
        "glow": "0 0 26px rgba(239, 68, 68, 0.28)",
        "bar": "linear-gradient(90deg, #DC2626, #EF4444)",
    },
    "Weak": {
        "color": "#F97316",
        "bg": "rgba(249, 115, 22, 0.12)",
        "border": "rgba(249, 115, 22, 0.55)",
        "glow": "0 0 24px rgba(249, 115, 22, 0.24)",
        "bar": "linear-gradient(90deg, #EA580C, #F97316)",
    },
    "Medium": {
        "color": "#9CA3AF",
        "bg": "rgba(156, 163, 175, 0.12)",
        "border": "rgba(156, 163, 175, 0.50)",
        "glow": "0 0 22px rgba(156, 163, 175, 0.20)",
        "bar": "linear-gradient(90deg, #6B7280, #9CA3AF)",
    },
    "Strong": {
        "color": "#22D3EE",
        "bg": "rgba(34, 211, 238, 0.12)",
        "border": "rgba(34, 211, 238, 0.55)",
        "glow": "0 0 26px rgba(34, 211, 238, 0.26)",
        "bar": "linear-gradient(90deg, #06B6D4, #22D3EE)",
    },
    "Very Strong": {
        "color": "#10B981",
        "bg": "rgba(16, 185, 129, 0.12)",
        "border": "rgba(16, 185, 129, 0.60)",
        "glow": "0 0 28px rgba(16, 185, 129, 0.28)",
        "bar": "linear-gradient(90deg, #059669, #10B981)",
    },
}


def inject_styles() -> None:
    """Inject the ObsidianKey dark theme stylesheet and web fonts."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600;700&display=swap');

        :root {
            --ok-bg: #0B0D12;
            --ok-card: #151922;
            --ok-card-elevated: #1A202C;
            --ok-border: #262C3A;
            --ok-violet: #8B5CF6;
            --ok-cyan: #22D3EE;
            --ok-text: #E5E7EB;
            --ok-muted: #9CA3AF;
            --ok-font-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            --ok-font-mono: 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
        }

        /* Global canvas and typography */
        html, body, .stApp {
            background-color: var(--ok-bg) !important;
            color: var(--ok-text) !important;
            font-family: var(--ok-font-sans) !important;
        }

        .stApp {
            background-image:
                radial-gradient(ellipse 80% 45% at 50% -10%, rgba(139, 92, 246, 0.14), transparent 70%),
                radial-gradient(ellipse 60% 35% at 85% 0%, rgba(34, 211, 238, 0.08), transparent 65%);
        }

        [data-testid="stHeader"] {
            background: rgba(11, 13, 18, 0.72) !important;
            backdrop-filter: blur(10px);
            border-bottom: 1px solid rgba(38, 44, 58, 0.5);
        }

        [data-testid="stMainBlockContainer"],
        .block-container {
            max-width: 920px !important;
            padding-top: 2.25rem !important;
            padding-bottom: 3.5rem !important;
        }

        h1, h2, h3, h4, p, li, label, span, div {
            font-family: var(--ok-font-sans);
        }

        h1, h2, h3 {
            color: var(--ok-text) !important;
            letter-spacing: -0.02em;
        }

        p, li {
            color: var(--ok-text);
        }

        .stCaption, [data-testid="stCaptionContainer"] p {
            color: var(--ok-muted) !important;
            font-size: 0.86rem !important;
        }

        code, pre, kbd, samp {
            font-family: var(--ok-font-mono) !important;
        }

        /* Header card */
        .ok-header {
            background: linear-gradient(145deg, rgba(21, 25, 34, 0.96), rgba(15, 19, 27, 0.96));
            border: 1px solid var(--ok-border);
            border-radius: 20px;
            padding: 1.35rem 1.5rem;
            margin-bottom: 1.35rem;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 1.25rem;
            flex-wrap: wrap;
            box-shadow: 0 12px 32px rgba(0, 0, 0, 0.35), 0 0 0 1px rgba(139, 92, 246, 0.06);
            transition: border-color 0.25s ease, box-shadow 0.25s ease;
        }

        .ok-header:hover {
            border-color: rgba(139, 92, 246, 0.45);
            box-shadow: 0 12px 36px rgba(0, 0, 0, 0.42), 0 0 28px rgba(139, 92, 246, 0.14);
        }

        .ok-brand {
            display: flex;
            align-items: center;
            gap: 1rem;
            min-width: 0;
        }

        .ok-logo-wrap {
            width: 52px;
            height: 52px;
            border-radius: 14px;
            background: linear-gradient(135deg, rgba(139, 92, 246, 0.24), rgba(34, 211, 238, 0.16));
            border: 1px solid rgba(139, 92, 246, 0.5);
            display: flex;
            align-items: center;
            justify-content: center;
            flex-shrink: 0;
            box-shadow: 0 0 22px rgba(139, 92, 246, 0.25);
        }

        .ok-title-group {
            min-width: 0;
        }

        .ok-brand-name {
            font-size: 1.55rem;
            font-weight: 800;
            line-height: 1.15;
            letter-spacing: -0.03em;
            background: linear-gradient(90deg, #FFFFFF 0%, #E5E7EB 55%, #22D3EE 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin: 0;
        }

        .ok-tagline {
            font-size: 0.92rem;
            color: var(--ok-muted);
            margin: 0.2rem 0 0 0;
        }

        .ok-header-meta {
            display: flex;
            flex-wrap: wrap;
            gap: 0.5rem;
            align-items: center;
        }

        .ok-pill-badge {
            display: inline-flex;
            align-items: center;
            gap: 0.42rem;
            padding: 0.42rem 0.8rem;
            border-radius: 999px;
            background: rgba(11, 13, 18, 0.78);
            border: 1px solid var(--ok-border);
            color: var(--ok-text);
            font-size: 0.8rem;
            font-weight: 500;
            white-space: nowrap;
        }

        .ok-pill-badge--accent {
            border-color: rgba(34, 211, 238, 0.38);
            color: #CFFAFE;
        }

        .ok-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: var(--ok-cyan);
            box-shadow: 0 0 10px var(--ok-cyan);
            display: inline-block;
        }

        /* Pill Tabs Navigation */
        .stTabs [data-baseweb="tab-list"] {
            background-color: var(--ok-card) !important;
            border: 1px solid var(--ok-border) !important;
            border-radius: 999px !important;
            padding: 5px !important;
            gap: 6px !important;
            margin-bottom: 1.25rem !important;
            flex-wrap: wrap !important;
            box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.03);
        }

        .stTabs [data-baseweb="tab-highlight"],
        .stTabs [data-baseweb="tab-border"] {
            display: none !important;
        }

        .stTabs [data-baseweb="tab"] {
            background: transparent !important;
            border: 1px solid transparent !important;
            border-radius: 999px !important;
            color: var(--ok-muted) !important;
            font-weight: 500 !important;
            font-size: 0.88rem !important;
            padding: 0.48rem 1rem !important;
            height: auto !important;
            transition: all 0.2s ease !important;
        }

        .stTabs [data-baseweb="tab"]:hover {
            color: var(--ok-text) !important;
            background: rgba(139, 92, 246, 0.1) !important;
            border-color: rgba(139, 92, 246, 0.28) !important;
        }

        .stTabs [data-baseweb="tab"][aria-selected="true"] {
            background: linear-gradient(135deg, rgba(139, 92, 246, 0.30), rgba(34, 211, 238, 0.16)) !important;
            border: 1px solid rgba(139, 92, 246, 0.65) !important;
            color: #FFFFFF !important;
            font-weight: 600 !important;
            box-shadow: 0 0 18px rgba(139, 92, 246, 0.24) !important;
        }

        .stTabs [data-baseweb="tab"] p {
            color: inherit !important;
            font-weight: inherit !important;
            margin: 0 !important;
        }

        /* Streamlit native bordered containers -> ObsidianKey Cards */
        [data-testid="stVerticalBlockBorderWrapper"] {
            background-color: var(--ok-card) !important;
            border: 1px solid var(--ok-border) !important;
            border-radius: 16px !important;
            padding: 0.35rem 0.35rem !important;
            transition: border-color 0.22s ease, box-shadow 0.22s ease !important;
        }

        [data-testid="stVerticalBlockBorderWrapper"]:hover {
            border-color: rgba(139, 92, 246, 0.42) !important;
            box-shadow: 0 0 24px rgba(139, 92, 246, 0.10) !important;
        }

        /* Custom HTML Cards */
        .ok-card {
            background-color: var(--ok-card);
            border: 1px solid var(--ok-border);
            border-radius: 16px;
            padding: 1.15rem 1.25rem;
            margin-bottom: 0.9rem;
            transition: border-color 0.22s ease, box-shadow 0.22s ease, transform 0.22s ease;
        }

        .ok-card:hover {
            border-color: rgba(139, 92, 246, 0.45);
            box-shadow: 0 0 24px rgba(139, 92, 246, 0.12);
        }

        .ok-section-title {
            font-size: 1.05rem;
            font-weight: 600;
            color: var(--ok-text);
            margin: 0 0 0.25rem 0;
        }

        .ok-section-sub {
            font-size: 0.88rem;
            color: var(--ok-muted);
            margin: 0 0 0.9rem 0;
        }

        /* Inputs, TextAreas, Selectboxes */
        [data-testid="stTextInput"] label p,
        [data-testid="stSelectbox"] label p,
        [data-testid="stSlider"] label p,
        [data-testid="stRadio"] > label p,
        [data-testid="stCheckbox"] label p {
            color: var(--ok-text) !important;
            font-weight: 500 !important;
        }

        [data-testid="stTextInput"] [data-baseweb="input"] {
            background-color: #0E1118 !important;
            border: 1px solid var(--ok-border) !important;
            border-radius: 12px !important;
            transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
        }

        [data-testid="stTextInput"] [data-baseweb="input"]:hover {
            border-color: #3A4358 !important;
        }

        [data-testid="stTextInput"] [data-baseweb="input"]:focus-within {
            border-color: var(--ok-violet) !important;
            box-shadow: 0 0 0 3px rgba(139, 92, 246, 0.24), 0 0 20px rgba(139, 92, 246, 0.16) !important;
        }

        [data-testid="stTextInput"] input {
            color: var(--ok-text) !important;
            font-family: var(--ok-font-mono) !important;
            font-size: 1.05rem !important;
            padding: 0.72rem 0.9rem !important;
            background: transparent !important;
            -webkit-text-fill-color: var(--ok-text) !important;
        }

        [data-testid="stTextInput"] input::placeholder {
            color: #6B7280 !important;
            -webkit-text-fill-color: #6B7280 !important;
        }

        [data-testid="stTextInput"] button {
            color: var(--ok-muted) !important;
            background: transparent !important;
        }

        [data-testid="stTextInput"] button:hover {
            color: var(--ok-cyan) !important;
        }

        /* Selectbox & Popover dropdowns */
        [data-testid="stSelectbox"] [data-baseweb="select"] > div {
            background-color: #0E1118 !important;
            border: 1px solid var(--ok-border) !important;
            border-radius: 12px !important;
            color: var(--ok-text) !important;
            transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
        }

        [data-testid="stSelectbox"] [data-baseweb="select"] > div:hover,
        [data-testid="stSelectbox"] [data-baseweb="select"] > div:focus-within {
            border-color: var(--ok-violet) !important;
            box-shadow: 0 0 0 3px rgba(139, 92, 246, 0.22) !important;
        }

        [data-testid="stSelectbox"] svg {
            fill: var(--ok-muted) !important;
        }

        [data-baseweb="popover"],
        [data-baseweb="menu"],
        ul[role="listbox"] {
            background-color: var(--ok-card) !important;
            border: 1px solid var(--ok-border) !important;
            border-radius: 12px !important;
            color: var(--ok-text) !important;
        }

        [role="option"] {
            background-color: transparent !important;
            color: var(--ok-text) !important;
        }

        [role="option"]:hover,
        [role="option"][aria-selected="true"] {
            background-color: rgba(139, 92, 246, 0.22) !important;
            color: #FFFFFF !important;
        }

        /* Sliders */
        [data-testid="stSlider"] [data-baseweb="slider"] [role="slider"] {
            background-color: var(--ok-violet) !important;
            border: 2px solid #FFFFFF !important;
            box-shadow: 0 0 12px rgba(139, 92, 246, 0.65) !important;
        }

        [data-testid="stSlider"] [data-testid="stTickBarMin"],
        [data-testid="stSlider"] [data-testid="stTickBarMax"],
        [data-testid="stSlider"] [data-testid="stThumbValue"] {
            color: var(--ok-text) !important;
        }

        /* Buttons */
        [data-testid="stButton"] > button {
            background: linear-gradient(135deg, #1E2433, #151922) !important;
            color: var(--ok-text) !important;
            border: 1px solid #323A4E !important;
            border-radius: 12px !important;
            padding: 0.55rem 1.15rem !important;
            font-weight: 600 !important;
            transition: all 0.2s ease !important;
        }

        [data-testid="stButton"] > button:hover {
            border-color: var(--ok-violet) !important;
            color: #FFFFFF !important;
            box-shadow: 0 0 20px rgba(139, 92, 246, 0.28) !important;
            transform: translateY(-1px);
        }

        [data-testid="stButton"] > button:focus-visible {
            outline: none !important;
            border-color: var(--ok-cyan) !important;
            box-shadow: 0 0 0 3px rgba(34, 211, 238, 0.28) !important;
        }

        [data-testid="stButton"] > button[kind="primary"] {
            background: linear-gradient(135deg, #8B5CF6, #6D28D9) !important;
            border-color: #A78BFA !important;
            color: #FFFFFF !important;
            box-shadow: 0 6px 20px rgba(139, 92, 246, 0.30) !important;
        }

        [data-testid="stButton"] > button[kind="primary"]:hover {
            background: linear-gradient(135deg, #9F7AEA, #7C3AED) !important;
            box-shadow: 0 8px 26px rgba(139, 92, 246, 0.45) !important;
        }

        /* Radio & Checkbox readability */
        [data-testid="stRadio"] label,
        [data-testid="stCheckbox"] label {
            color: var(--ok-text) !important;
        }

        /* Alerts */
        [data-testid="stAlert"] {
            border-radius: 12px !important;
            border: 1px solid var(--ok-border) !important;
            background-color: var(--ok-card) !important;
            color: var(--ok-text) !important;
        }

        [data-testid="stAlert"] p {
            color: var(--ok-text) !important;
        }

        /* Code blocks & long hash wrapping */
        [data-testid="stCode"],
        [data-testid="stCodeBlock"] {
            border: 1px solid var(--ok-border) !important;
            border-radius: 12px !important;
            background-color: #0B0D12 !important;
            overflow: visible !important;
        }

        [data-testid="stCode"] pre,
        [data-testid="stCodeBlock"] pre {
            background-color: #0B0D12 !important;
            color: #E5E7EB !important;
            font-family: var(--ok-font-mono) !important;
            white-space: pre-wrap !important;
            word-break: break-all !important;
            overflow-wrap: anywhere !important;
            padding-right: 2.75rem !important;
        }

        [data-testid="stCode"] code,
        [data-testid="stCodeBlock"] code {
            font-family: var(--ok-font-mono) !important;
            color: #E5E7EB !important;
            white-space: pre-wrap !important;
            word-break: break-all !important;
            overflow-wrap: anywhere !important;
        }

        [data-testid="stCode"] button,
        [data-testid="stCodeBlock"] button {
            color: var(--ok-muted) !important;
            opacity: 1 !important;
            background: rgba(21, 25, 34, 0.85) !important;
            border: 1px solid var(--ok-border) !important;
            border-radius: 8px !important;
        }

        [data-testid="stCode"] button:hover,
        [data-testid="stCodeBlock"] button:hover {
            color: var(--ok-cyan) !important;
            border-color: var(--ok-cyan) !important;
        }

        /* Progress bar */
        [data-testid="stProgress"] > div > div > div > div {
            background: linear-gradient(90deg, var(--ok-violet), var(--ok-cyan)) !important;
        }

        [data-testid="stProgress"] [data-testid="stMarkdownContainer"] p {
            color: var(--ok-muted) !important;
            font-family: var(--ok-font-mono) !important;
            font-size: 0.84rem !important;
        }

        /* Analyzer: Strength Meter & Verdict */
        .ok-strength-card {
            border-radius: 16px;
            padding: 1.15rem 1.25rem;
            margin: 0.9rem 0 1rem 0;
            transition: all 0.25s ease;
        }

        .ok-strength-top {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 0.75rem;
            flex-wrap: wrap;
            margin-bottom: 0.65rem;
        }

        .ok-strength-badge {
            display: inline-flex;
            align-items: center;
            gap: 0.45rem;
            font-weight: 700;
            font-size: 1rem;
            letter-spacing: -0.01em;
        }

        .ok-strength-score {
            font-family: var(--ok-font-mono);
            font-size: 0.88rem;
            font-weight: 600;
            padding: 0.22rem 0.65rem;
            border-radius: 999px;
            background: rgba(11, 13, 18, 0.65);
            border: 1px solid rgba(255, 255, 255, 0.12);
            color: var(--ok-text);
        }

        .ok-meter-track {
            width: 100%;
            height: 10px;
            border-radius: 999px;
            background: rgba(11, 13, 18, 0.85);
            border: 1px solid rgba(255, 255, 255, 0.08);
            overflow: hidden;
            margin-bottom: 0.65rem;
        }

        .ok-meter-fill {
            height: 100%;
            border-radius: 999px;
            transition: width 0.35s ease;
        }

        .ok-strength-msg {
            margin: 0;
            color: var(--ok-text);
            font-size: 0.94rem;
            line-height: 1.45;
        }

        /* Analyzer: 3 Metric Cards (no truncation on crack time) */
        .ok-metrics-grid {
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 0.85rem;
            margin: 0.75rem 0 0.4rem 0;
        }

        .ok-metric-card {
            background: var(--ok-card);
            border: 1px solid var(--ok-border);
            border-radius: 16px;
            padding: 1rem 1.1rem;
            min-width: 0;
            transition: border-color 0.2s ease, box-shadow 0.2s ease;
        }

        .ok-metric-card:hover {
            border-color: rgba(34, 211, 238, 0.45);
            box-shadow: 0 0 20px rgba(34, 211, 238, 0.10);
        }

        .ok-metric-label {
            font-size: 0.78rem;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: var(--ok-muted);
            margin-bottom: 0.42rem;
            font-weight: 600;
        }

        .ok-metric-value {
            font-family: var(--ok-font-mono);
            font-size: 1.35rem;
            font-weight: 700;
            color: var(--ok-text);
            line-height: 1.25;
            white-space: normal;
            overflow-wrap: anywhere;
            word-break: break-word;
        }

        /* Analyzer: Checklist & Problems */
        .ok-check-grid {
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 0.55rem;
            margin-top: 0.5rem;
        }

        .ok-check-item {
            display: flex;
            align-items: center;
            gap: 0.55rem;
            padding: 0.6rem 0.8rem;
            border-radius: 12px;
            background: rgba(11, 13, 18, 0.55);
            border: 1px solid var(--ok-border);
            font-size: 0.88rem;
            color: var(--ok-text);
        }

        .ok-check-item--pass {
            border-color: rgba(16, 185, 129, 0.35);
        }

        .ok-check-item--fail {
            border-color: rgba(239, 68, 68, 0.30);
            color: var(--ok-muted);
        }

        .ok-problem-list {
            display: flex;
            flex-direction: column;
            gap: 0.5rem;
            margin-top: 0.5rem;
        }

        .ok-problem-item {
            padding: 0.65rem 0.9rem;
            border-radius: 12px;
            background: rgba(239, 68, 68, 0.09);
            border: 1px solid rgba(239, 68, 68, 0.35);
            color: #FCA5A5;
            font-size: 0.9rem;
            line-height: 1.4;
        }

        /* Hashing cards */
        .ok-algo-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 0.5rem;
            margin-bottom: 0.45rem;
            flex-wrap: wrap;
        }

        .ok-algo-name {
            font-weight: 700;
            font-size: 0.95rem;
            color: var(--ok-text);
        }

        .ok-algo-tag {
            font-family: var(--ok-font-mono);
            font-size: 0.74rem;
            padding: 0.18rem 0.55rem;
            border-radius: 999px;
            background: rgba(139, 92, 246, 0.14);
            border: 1px solid rgba(139, 92, 246, 0.35);
            color: #DDD6FE;
        }

        /* Terminal panel for Brute-Force Simulation */
        .ok-terminal {
            background: #07090E;
            border: 1px solid var(--ok-border);
            border-radius: 16px;
            overflow: hidden;
            margin: 0.9rem 0;
            box-shadow: 0 12px 30px rgba(0, 0, 0, 0.45);
        }

        .ok-terminal-bar {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 0.6rem 1rem;
            background: #10141D;
            border-bottom: 1px solid var(--ok-border);
        }

        .ok-terminal-dots {
            display: flex;
            gap: 6px;
            align-items: center;
        }

        .ok-terminal-dots span {
            width: 10px;
            height: 10px;
            border-radius: 50%;
            display: inline-block;
        }

        .ok-terminal-title {
            font-family: var(--ok-font-mono);
            font-size: 0.76rem;
            color: var(--ok-muted);
            letter-spacing: 0.04em;
        }

        .ok-terminal-body {
            padding: 1rem 1.15rem;
            font-family: var(--ok-font-mono);
            font-size: 0.88rem;
            line-height: 1.6;
            color: var(--ok-text);
            white-space: pre-wrap;
            overflow-wrap: anywhere;
            word-break: break-word;
        }

        .ok-term-line {
            margin: 0.2rem 0;
        }

        .ok-term-prompt {
            color: var(--ok-violet);
            font-weight: 700;
        }

        .ok-term-cyan {
            color: var(--ok-cyan);
        }

        .ok-term-danger {
            color: #F87171;
            font-weight: 600;
        }

        .ok-term-ok {
            color: #34D399;
            font-weight: 600;
        }

        /* About: Team cards */
        .ok-team-grid {
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 0.85rem;
            margin-top: 0.65rem;
        }

        .ok-team-card {
            background: var(--ok-card);
            border: 1px solid var(--ok-border);
            border-radius: 16px;
            padding: 1.1rem 1rem;
            transition: border-color 0.22s ease, box-shadow 0.22s ease, transform 0.22s ease;
        }

        .ok-team-card:hover {
            border-color: rgba(139, 92, 246, 0.55);
            box-shadow: 0 0 24px rgba(139, 92, 246, 0.16);
            transform: translateY(-2px);
        }

        .ok-avatar {
            width: 40px;
            height: 40px;
            border-radius: 12px;
            background: linear-gradient(135deg, rgba(139, 92, 246, 0.28), rgba(34, 211, 238, 0.20));
            border: 1px solid rgba(139, 92, 246, 0.45);
            color: #FFFFFF;
            font-weight: 700;
            font-size: 0.88rem;
            display: flex;
            align-items: center;
            justify-content: center;
            margin-bottom: 0.75rem;
            font-family: var(--ok-font-mono);
        }

        .ok-team-name {
            font-weight: 600;
            font-size: 0.95rem;
            color: var(--ok-text);
            margin-bottom: 0.25rem;
            line-height: 1.3;
        }

        .ok-team-roll {
            font-family: var(--ok-font-mono);
            font-size: 0.8rem;
            color: var(--ok-cyan);
        }

        /* Responsive adjustments */
        @media (max-width: 720px) {
            [data-testid="stMainBlockContainer"],
            .block-container {
                padding-top: 1.25rem !important;
                padding-left: 0.9rem !important;
                padding-right: 0.9rem !important;
            }

            .ok-header {
                padding: 1.05rem 1rem;
            }

            .ok-metrics-grid,
            .ok-check-grid,
            .ok-team-grid {
                grid-template-columns: 1fr;
            }

            .ok-metric-value {
                font-size: 1.2rem;
            }

            .stTabs [data-baseweb="tab-list"] {
                border-radius: 16px !important;
                padding: 6px !important;
            }

            .stTabs [data-baseweb="tab"] {
                font-size: 0.82rem !important;
                padding: 0.4rem 0.78rem !important;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_header(using_dataset: bool, dataset_count: int) -> None:
    """Render the ObsidianKey top header with key logo, tagline, and dataset count."""
    dataset_label = (
        f"{dataset_count:,} leaked passwords"
        if using_dataset
        else f"Fallback list ({dataset_count})"
    )
    key_svg = """
    <svg width="28" height="28" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
        <path d="M15.5 2C12.4624 2 10 4.46243 10 7.5C10 8.38798 10.2104 9.22684 10.5841 9.9693L3.29289 17.2605C3.10536 17.448 3 17.7024 3 17.9676V20.5C3 21.0523 3.44772 21.5 4 21.5H6.5C7.05228 21.5 7.5 21.0523 7.5 20.5V19H9C9.55228 19 10 18.5523 10 18V16.5H11.5C11.7652 16.5 12.0196 16.3946 12.2071 16.2071L13.5307 14.8835C14.1424 15.1496 14.8056 15.3 15.5 15.3C18.5376 15.3 21 12.8376 21 9.8C21 5.49218 18.5376 2 15.5 2Z" stroke="#22D3EE" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
        <circle cx="16" cy="7.5" r="1.75" fill="#8B5CF6"/>
    </svg>
    """
    st.markdown(
        f"""
        <div class="ok-header">
            <div class="ok-brand">
                <div class="ok-logo-wrap">{key_svg}</div>
                <div class="ok-title-group">
                    <h1 class="ok-brand-name">ObsidianKey</h1>
                    <p class="ok-tagline">Test it before attackers do.</p>
                </div>
            </div>
            <div class="ok-header-meta">
                <span class="ok-pill-badge ok-pill-badge--accent">
                    <span class="ok-dot"></span>{html.escape(dataset_label)}
                </span>
                <span class="ok-pill-badge">Zero storage &middot; No logging</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_strength_meter(level: str, score: int, message: str) -> None:
    """Render the colored strength meter and glowing verdict card for the Analyzer page."""
    theme = STRENGTH_THEMES.get(level, STRENGTH_THEMES["Medium"])
    width = max(4, min(100, int(score))) if score > 0 else 4
    st.markdown(
        f"""
        <div class="ok-strength-card" style="background:{theme['bg']}; border:1px solid {theme['border']}; box-shadow:{theme['glow']};">
            <div class="ok-strength-top">
                <div class="ok-strength-badge" style="color:{theme['color']};">
                    <span>&#9679;</span>
                    <span>{html.escape(level)}</span>
                </div>
                <div class="ok-strength-score">Score {int(score)} / 100</div>
            </div>
            <div class="ok-meter-track">
                <div class="ok-meter-fill" style="width:{width}%; background:{theme['bar']};"></div>
            </div>
            <p class="ok-strength-msg">{html.escape(message)}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_metrics(length: int, entropy: float, crack_time: str) -> None:
    """Render the 3 analyzer metric cards without cutting off long values."""
    st.markdown(
        f"""
        <div class="ok-metrics-grid">
            <div class="ok-metric-card">
                <div class="ok-metric-label">Length</div>
                <div class="ok-metric-value">{int(length)} chars</div>
            </div>
            <div class="ok-metric-card">
                <div class="ok-metric-label">Entropy</div>
                <div class="ok-metric-value">{entropy:.1f} bits</div>
            </div>
            <div class="ok-metric-card">
                <div class="ok-metric-label">Estimated Crack Time*</div>
                <div class="ok-metric-value">{html.escape(crack_time)}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_checklist(checks: dict) -> None:
    """Render the password security checklist in a clean two-column grid."""
    items = []
    for name, ok in checks.items():
        cls = "ok-check-item ok-check-item--pass" if ok else "ok-check-item ok-check-item--fail"
        icon = '<span style="color:#10B981;font-weight:700;">&#10003;</span>' if ok else '<span style="color:#EF4444;font-weight:700;">&#10005;</span>'
        items.append(f'<div class="{cls}">{icon}<span>{html.escape(name)}</span></div>')
    st.markdown(f'<div class="ok-check-grid">{"".join(items)}</div>', unsafe_allow_html=True)


def render_problems(patterns: list) -> None:
    """Render detected password weaknesses."""
    items = [
        f'<div class="ok-problem-item">&#9888; {html.escape(p)}</div>'
        for p in patterns
    ]
    st.markdown(f'<div class="ok-problem-list">{"".join(items)}</div>', unsafe_allow_html=True)


def render_terminal_box(title: str, lines_html: list[str]) -> None:
    """Render a terminal-style output panel for the Brute-Force Simulation page."""
    body = "".join(f'<div class="ok-term-line">{line}</div>' for line in lines_html)
    st.markdown(
        f"""
        <div class="ok-terminal">
            <div class="ok-terminal-bar">
                <div class="ok-terminal-dots">
                    <span style="background:#EF4444;"></span>
                    <span style="background:#F59E0B;"></span>
                    <span style="background:#10B981;"></span>
                </div>
                <div class="ok-terminal-title">{html.escape(title)}</div>
            </div>
            <div class="ok-terminal-body">{body}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_team_cards(members: list[tuple[str, str, str]]) -> None:
    """Render the About page team cards."""
    cards = [
        (
            '<div class="ok-team-card">'
            f'<div class="ok-avatar">{html.escape(initials)}</div>'
            f'<div class="ok-team-name">{html.escape(name)}</div>'
            f'<div class="ok-team-roll">{html.escape(roll)}</div>'
            '</div>'
        )
        for initials, name, roll in members
    ]
    st.markdown(f'<div class="ok-team-grid">{"".join(cards)}</div>', unsafe_allow_html=True)
