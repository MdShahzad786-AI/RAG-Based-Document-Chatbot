"""
UI Styles, Lucide SVG Icons, and HTML Component Helpers
for Enterprise Document Intelligence (Blue & White SaaS Theme).
"""

import html


# ---------------------------------------------------------------------------
# Consistent Lucide-style SVG Icons (stroke-width: 1.75, crisp 16-20px)
# ---------------------------------------------------------------------------

ICONS = {
    "logo": """<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/><polyline points="10 9 9 9 8 9"/></svg>""",
    "file_text": """<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/></svg>""",
    "upload": """<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/></svg>""",
    "check_circle": """<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg>""",
    "info": """<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/><line x1="12" y1="8" x2="12.01" y2="8"/></svg>""",
    "sparkles": """<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="m12 3-1.912 5.813a2 2 0 0 1-1.275 1.275L3 12l5.813 1.912a2 2 0 0 1 1.275 1.275L12 21l1.912-5.813a2 2 0 0 1 1.275-1.275L21 12l-5.813-1.912a2 2 0 0 1-1.275-1.275L12 3Z"/></svg>""",
    "search": """<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>""",
    "book_open": """<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/></svg>""",
    "layers": """<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/></svg>""",
    "clock": """<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>""",
    "shield": """<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>""",
    "alert": """<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>""",
}


def get_custom_css() -> str:
    """Returns the complete Blue & White SaaS CSS stylesheet for Streamlit."""
    return """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    :root {
        --primary-blue: #2563EB;
        --secondary-blue: #3B82F6;
        --light-blue: #EFF6FF;
        --deep-navy: #0F172A;
        --bg-slate: #F8FAFC;
        --pure-white: #FFFFFF;
        --text-primary: #0F172A;
        --text-secondary: #64748B;
        --border-color: #E2E8F0;
        --success-green: #16A34A;
        --error-red: #DC2626;
        --amber-warn: #D97706;
    }

    html {
        scroll-behavior: smooth;
    }

    @media (prefers-reduced-motion: reduce) {
        html {
            scroll-behavior: auto;
        }
        *, *::before, *::after {
            animation-duration: 0.01ms !important;
            transition-duration: 0.01ms !important;
        }
    }

    /* Base App Styling */
    .stApp {
        background-color: var(--bg-slate);
        color: var(--text-primary);
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    }

    .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp p, .stApp li, .stApp label, .stApp input, .stApp textarea, .stApp button {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    }

    /* Preserve Streamlit's Material Symbols icon font for sidebar/expander toggles */
    [data-testid="stIconMaterial"], .material-symbols-rounded, .material-icons {
        font-family: 'Material Symbols Rounded', 'Material Icons', sans-serif !important;
    }

    /* Keep navbar cleanly below Streamlit's top header bar */
    .block-container {
        padding-top: 3.75rem !important;
        padding-bottom: 3rem !important;
        max-width: 1200px !important;
    }

    /* Hide default Streamlit footer & menu clutter, keep header clean */
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
    [data-testid="stHeader"] {
        background-color: rgba(248, 250, 252, 0.85);
        backdrop-filter: blur(8px);
        border-bottom: 1px solid transparent;
    }

    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background-color: var(--pure-white);
        border-right: 1px solid var(--border-color);
    }

    [data-testid="stSidebar"] > div:first-child {
        padding-top: 1.5rem;
    }

    /* Navigation Bar */
    .edi-navbar {
        background-color: var(--pure-white);
        border: 1px solid var(--border-color);
        border-radius: 10px;
        padding: 0.75rem 1.25rem;
        margin-bottom: 2rem;
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 1rem;
        box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
        flex-wrap: wrap;
    }

    .edi-nav-brand, .edi-nav-brand:hover, .edi-nav-brand * {
        display: flex;
        align-items: center;
        gap: 0.65rem;
        text-decoration: none !important;
    }

    .edi-nav-logo {
        width: 34px;
        height: 34px;
        border-radius: 8px;
        background-color: var(--primary-blue);
        color: var(--pure-white);
        display: inline-flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
    }

    .edi-nav-title {
        font-size: 0.98rem;
        font-weight: 700;
        color: var(--deep-navy);
        letter-spacing: -0.01em;
    }

    .edi-nav-links {
        display: flex;
        align-items: center;
        gap: 1.25rem;
        flex-wrap: wrap;
    }

    .edi-nav-link {
        font-size: 0.875rem;
        font-weight: 500;
        color: var(--text-secondary) !important;
        text-decoration: none !important;
        transition: color 0.15s ease;
    }

    .edi-nav-link:hover {
        color: var(--primary-blue) !important;
    }

    .edi-status-pill {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        padding: 4px 10px;
        border-radius: 9999px;
        font-size: 0.75rem;
        font-weight: 600;
        border: 1px solid var(--border-color);
        background-color: var(--bg-slate);
        color: var(--text-primary);
    }

    .edi-status-dot {
        width: 7px;
        height: 7px;
        border-radius: 50%;
        display: inline-block;
    }

    .dot-green { background-color: var(--success-green); }
    .dot-amber { background-color: var(--amber-warn); }
    .dot-red { background-color: var(--error-red); }
    .dot-gray { background-color: #94A3B8; }

    /* Hero Section */
    .edi-hero-eyebrow {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        background-color: var(--light-blue);
        color: var(--primary-blue);
        border: 1px solid #BFDBFE;
        border-radius: 6px;
        padding: 4px 10px;
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        margin-bottom: 1rem;
    }

    .edi-hero-title {
        font-size: clamp(1.85rem, 3.2vw, 2.75rem);
        font-weight: 700;
        line-height: 1.15;
        letter-spacing: -0.025em;
        color: var(--deep-navy);
        margin: 0 0 1rem 0;
    }

    .edi-hero-accent {
        color: var(--primary-blue);
    }

    .edi-hero-desc {
        font-size: 1.02rem;
        line-height: 1.65;
        color: var(--text-secondary);
        margin: 0 0 1.5rem 0;
        max-width: 540px;
    }

    .edi-cta-row {
        display: flex;
        align-items: center;
        gap: 0.75rem;
        flex-wrap: wrap;
        margin-bottom: 1rem;
    }

    .edi-btn-primary {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        background-color: var(--primary-blue);
        color: var(--pure-white) !important;
        font-size: 0.9rem;
        font-weight: 600;
        padding: 0.65rem 1.25rem;
        border-radius: 8px;
        text-decoration: none !important;
        border: 1px solid var(--primary-blue);
        transition: background-color 0.15s ease, box-shadow 0.15s ease, transform 0.15s ease;
        box-shadow: 0 1px 2px rgba(37, 99, 235, 0.18);
    }

    .edi-btn-primary:hover {
        background-color: #1D4ED8;
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.25);
        transform: translateY(-1px);
    }

    .edi-btn-secondary {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        background-color: var(--pure-white);
        color: var(--deep-navy) !important;
        font-size: 0.9rem;
        font-weight: 600;
        padding: 0.65rem 1.25rem;
        border-radius: 8px;
        text-decoration: none !important;
        border: 1px solid var(--border-color);
        transition: background-color 0.15s ease, border-color 0.15s ease;
    }

    .edi-btn-secondary:hover {
        background-color: var(--bg-slate);
        border-color: #CBD5E1;
    }

    /* Product Preview Card in Hero */
    .edi-preview-shell {
        background-color: var(--pure-white);
        border: 1px solid var(--border-color);
        border-radius: 12px;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.06);
        overflow: hidden;
    }

    .edi-preview-topbar {
        background-color: var(--bg-slate);
        border-bottom: 1px solid var(--border-color);
        padding: 0.65rem 1rem;
        display: flex;
        align-items: center;
        justify-content: space-between;
        font-size: 0.78rem;
        font-weight: 600;
        color: var(--text-secondary);
    }

    .edi-preview-body {
        padding: 1rem;
        display: flex;
        flex-direction: column;
        gap: 0.85rem;
    }

    .edi-preview-doc-bar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        background-color: var(--bg-slate);
        border: 1px solid var(--border-color);
        border-radius: 8px;
        padding: 0.55rem 0.75rem;
        font-size: 0.8rem;
    }

    .edi-preview-q {
        background-color: var(--light-blue);
        border: 1px solid #BFDBFE;
        border-radius: 8px;
        padding: 0.65rem 0.85rem;
        font-size: 0.83rem;
        color: var(--deep-navy);
        font-weight: 500;
        align-self: flex-end;
        max-width: 90%;
    }

    .edi-preview-a {
        background-color: var(--pure-white);
        border: 1px solid var(--border-color);
        border-radius: 8px;
        padding: 0.8rem 0.9rem;
        font-size: 0.83rem;
        line-height: 1.5;
        color: var(--text-primary);
    }

    .edi-preview-cite {
        margin-top: 0.6rem;
        padding-top: 0.55rem;
        border-top: 1px solid var(--border-color);
        display: flex;
        align-items: center;
        gap: 0.5rem;
        font-size: 0.75rem;
        color: var(--primary-blue);
        font-weight: 600;
    }

    /* Section Headers */
    .edi-section-header {
        margin-top: 2.25rem;
        margin-bottom: 1.25rem;
    }

    .edi-section-title {
        font-size: 1.4rem;
        font-weight: 700;
        color: var(--deep-navy);
        letter-spacing: -0.015em;
        margin: 0 0 0.35rem 0;
    }

    .edi-section-desc {
        font-size: 0.95rem;
        color: var(--text-secondary);
        margin: 0;
    }

    /* Upload Workspace Card & File Uploader Override */
    .edi-workspace-card {
        background-color: var(--pure-white);
        border: 1px solid var(--border-color);
        border-radius: 12px;
        padding: 1.5rem;
        box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
    }

    [data-testid="stFileUploader"] {
        background-color: var(--pure-white);
        border: 1.5px dashed #93C5FD;
        border-radius: 10px;
        padding: 1.25rem;
        transition: border-color 0.2s ease, background-color 0.2s ease;
    }

    [data-testid="stFileUploader"]:hover {
        border-color: var(--primary-blue);
        background-color: var(--light-blue);
    }

    [data-testid="stFileUploaderDropzone"] {
        background-color: transparent !important;
        border: none !important;
    }

    [data-testid="stFileUploaderDropzoneInstructions"] div span {
        color: var(--deep-navy) !important;
        font-weight: 600 !important;
    }

    [data-testid="stFileUploaderDropzoneInstructions"] div small {
        color: var(--text-secondary) !important;
    }

    /* Streamlit Primary & Secondary Buttons */
    div.stButton > button {
        border-radius: 8px !important;
        font-weight: 600 !important;
        font-size: 0.875rem !important;
        padding: 0.5rem 1rem !important;
        transition: all 0.15s ease !important;
    }

    div.stButton > button[kind="primary"] {
        background-color: var(--primary-blue) !important;
        border: 1px solid var(--primary-blue) !important;
        color: var(--pure-white) !important;
        box-shadow: 0 1px 2px rgba(37, 99, 235, 0.16) !important;
    }

    div.stButton > button[kind="primary"]:hover {
        background-color: #1D4ED8 !important;
        border-color: #1D4ED8 !important;
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.22) !important;
        transform: translateY(-1px);
    }

    div.stButton > button[kind="secondary"] {
        background-color: var(--pure-white) !important;
        border: 1px solid var(--border-color) !important;
        color: var(--deep-navy) !important;
    }

    div.stButton > button[kind="secondary"]:hover {
        background-color: var(--light-blue) !important;
        border-color: #93C5FD !important;
        color: var(--primary-blue) !important;
    }

    /* Document List Rows */
    .edi-doc-list {
        border: 1px solid var(--border-color);
        border-radius: 10px;
        background-color: var(--pure-white);
        overflow: hidden;
        margin-top: 1rem;
        margin-bottom: 1rem;
    }

    .edi-doc-list-header {
        background-color: var(--bg-slate);
        padding: 0.6rem 1rem;
        border-bottom: 1px solid var(--border-color);
        font-size: 0.78rem;
        font-weight: 600;
        color: var(--text-secondary);
        text-transform: uppercase;
        letter-spacing: 0.04em;
        display: flex;
        justify-content: space-between;
    }

    .edi-doc-row {
        padding: 0.75rem 1rem;
        border-bottom: 1px solid var(--border-color);
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 0.75rem;
        transition: background-color 0.15s ease;
    }

    .edi-doc-row:last-child {
        border-bottom: none;
    }

    .edi-doc-row:hover {
        background-color: var(--bg-slate);
    }

    .edi-doc-info {
        display: flex;
        align-items: center;
        gap: 0.75rem;
        min-width: 0;
        flex: 1;
    }

    .edi-doc-icon {
        width: 32px;
        height: 32px;
        border-radius: 7px;
        background-color: var(--light-blue);
        color: var(--primary-blue);
        display: inline-flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
    }

    .edi-doc-name {
        font-size: 0.875rem;
        font-weight: 600;
        color: var(--deep-navy);
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }

    .edi-doc-meta {
        font-size: 0.76rem;
        color: var(--text-secondary);
    }

    .edi-doc-badges {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        flex-shrink: 0;
    }

    .edi-badge {
        display: inline-flex;
        align-items: center;
        gap: 5px;
        padding: 3px 9px;
        border-radius: 6px;
        font-size: 0.74rem;
        font-weight: 600;
    }

    .badge-blue {
        background-color: var(--light-blue);
        color: var(--primary-blue);
        border: 1px solid #BFDBFE;
    }

    .badge-green {
        background-color: #F0FDF4;
        color: var(--success-green);
        border: 1px solid #BBF7D0;
    }

    .badge-amber {
        background-color: #FFFBEB;
        color: var(--amber-warn);
        border: 1px solid #FDE68A;
    }

    .badge-gray {
        background-color: var(--bg-slate);
        color: var(--text-secondary);
        border: 1px solid var(--border-color);
    }

    .badge-red {
        background-color: #FEF2F2;
        color: var(--error-red);
        border: 1px solid #FECACA;
    }

    /* Knowledge Base Ready Card */
    .edi-ready-card {
        background-color: var(--pure-white);
        border: 1px solid #BBF7D0;
        border-left: 4px solid var(--success-green);
        border-radius: 10px;
        padding: 1.25rem 1.5rem;
        margin-top: 1rem;
        margin-bottom: 1rem;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
    }

    .edi-ready-title {
        display: flex;
        align-items: center;
        gap: 8px;
        font-size: 1.05rem;
        font-weight: 700;
        color: var(--deep-navy);
        margin-bottom: 0.35rem;
    }

    .edi-ready-desc {
        font-size: 0.9rem;
        color: var(--text-secondary);
        margin: 0;
    }

    /* Sidebar Compact System Status Card */
    .edi-sys-card {
        background-color: var(--bg-slate);
        border: 1px solid var(--border-color);
        border-radius: 10px;
        padding: 0.9rem;
        margin-bottom: 1rem;
    }

    .edi-sys-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 0.75rem;
        padding-bottom: 0.55rem;
        border-bottom: 1px solid var(--border-color);
    }

    .edi-sys-title {
        font-size: 0.78rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: var(--text-secondary);
    }

    .edi-sys-row {
        display: flex;
        align-items: center;
        justify-content: space-between;
        font-size: 0.8rem;
        padding: 0.3rem 0;
    }

    .edi-sys-label {
        color: var(--text-secondary);
    }

    .edi-sys-val {
        font-weight: 600;
        color: var(--deep-navy);
        display: inline-flex;
        align-items: center;
        gap: 5px;
    }

    .edi-sidebar-doc {
        display: flex;
        align-items: center;
        gap: 8px;
        padding: 0.5rem 0.65rem;
        background-color: var(--pure-white);
        border: 1px solid var(--border-color);
        border-radius: 8px;
        margin-bottom: 0.45rem;
    }

    .edi-sidebar-doc-name {
        font-size: 0.8rem;
        font-weight: 500;
        color: var(--deep-navy);
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
        flex: 1;
    }

    /* Chat Workspace Header & Empty State */
    .edi-chat-header {
        background-color: var(--pure-white);
        border: 1px solid var(--border-color);
        border-radius: 10px;
        padding: 1rem 1.25rem;
        margin-bottom: 1.25rem;
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 1rem;
        flex-wrap: wrap;
    }

    .edi-empty-chat {
        background-color: var(--pure-white);
        border: 1px solid var(--border-color);
        border-radius: 12px;
        padding: 2rem 1.5rem;
        text-align: center;
        margin-bottom: 1.25rem;
    }

    .edi-empty-icon {
        width: 42px;
        height: 42px;
        border-radius: 10px;
        background-color: var(--light-blue);
        color: var(--primary-blue);
        display: inline-flex;
        align-items: center;
        justify-content: center;
        margin-bottom: 0.85rem;
    }

    /* Chat Message Styling */
    [data-testid="stChatMessage"] {
        border-radius: 10px !important;
        padding: 1rem 1.15rem !important;
        margin-bottom: 0.85rem !important;
        border: 1px solid var(--border-color) !important;
        background-color: var(--pure-white) !important;
        box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03) !important;
    }

    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
        background-color: var(--light-blue) !important;
        border-color: #BFDBFE !important;
    }

    [data-testid="stChatMessage"] p {
        line-height: 1.65;
        color: var(--text-primary);
    }

    /* Citation Cards */
    .edi-citations-wrap {
        margin-top: 0.9rem;
        padding-top: 0.75rem;
        border-top: 1px solid var(--border-color);
    }

    .edi-citations-label {
        font-size: 0.75rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: var(--text-secondary);
        margin-bottom: 0.5rem;
        display: flex;
        align-items: center;
        gap: 6px;
    }

    .edi-citation-card {
        background-color: var(--bg-slate);
        border: 1px solid var(--border-color);
        border-radius: 8px;
        padding: 0.6rem 0.8rem;
        height: 100%;
        transition: border-color 0.15s ease;
    }

    .edi-citation-card:hover {
        border-color: #93C5FD;
    }

    .edi-citation-file {
        font-size: 0.8rem;
        font-weight: 600;
        color: var(--deep-navy);
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
        display: flex;
        align-items: center;
        gap: 6px;
    }

    .edi-citation-page {
        font-size: 0.75rem;
        font-weight: 500;
        color: var(--primary-blue);
        margin-top: 0.2rem;
    }

    /* Information Not Found Card */
    .edi-not-found-card {
        background-color: var(--light-blue);
        border: 1px solid #BFDBFE;
        border-radius: 8px;
        padding: 0.9rem 1rem;
        display: flex;
        align-items: flex-start;
        gap: 0.75rem;
        margin-top: 0.25rem;
    }

    .edi-not-found-icon {
        color: var(--primary-blue);
        flex-shrink: 0;
        margin-top: 2px;
    }

    .edi-not-found-title {
        font-size: 0.88rem;
        font-weight: 700;
        color: var(--deep-navy);
        margin-bottom: 0.2rem;
    }

    .edi-not-found-body {
        font-size: 0.85rem;
        color: var(--text-secondary);
        line-height: 1.5;
        margin: 0;
    }

    /* Info / How It Works Cards */
    .edi-info-card {
        background-color: var(--pure-white);
        border: 1px solid var(--border-color);
        border-radius: 10px;
        padding: 1.25rem;
        height: 100%;
    }

    .edi-step-num {
        width: 26px;
        height: 26px;
        border-radius: 6px;
        background-color: var(--light-blue);
        color: var(--primary-blue);
        font-size: 0.8rem;
        font-weight: 700;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        margin-bottom: 0.75rem;
    }

    /* Chat Input Polish */
    [data-testid="stChatInput"] {
        border-color: var(--border-color) !important;
        background-color: var(--pure-white) !important;
        border-radius: 10px !important;
    }

    /* Mobile Responsiveness */
    @media (max-width: 768px) {
        .block-container {
            padding-left: 1rem !important;
            padding-right: 1rem !important;
        }
        .edi-navbar {
            padding: 0.65rem 0.9rem;
        }
        .edi-nav-links {
            gap: 0.75rem;
        }
        .edi-doc-row {
            flex-direction: column;
            align-items: flex-start;
        }
        .edi-doc-badges {
            width: 100%;
            justify-content: flex-start;
        }
    }
    </style>
    """


def _clean_html(raw: str) -> str:
    """Strips leading indentation per line so Streamlit markdown never treats HTML as code."""
    return "\n".join(line.lstrip() for line in raw.splitlines())


def render_navbar(status_label: str, dot_class: str) -> str:
    """Renders the compact white top navigation bar."""
    return _clean_html(f"""
    <nav class="edi-navbar">
        <a href="#top" class="edi-nav-brand">
            <span class="edi-nav-logo">{ICONS["logo"]}</span>
            <span class="edi-nav-title">Enterprise Document Intelligence</span>
        </a>
        <div class="edi-nav-links">
            <a href="#workspace" class="edi-nav-link">Workspace</a>
            <a href="#how-it-works" class="edi-nav-link">Documentation</a>
            <a href="#help-support" class="edi-nav-link">Help &amp; Support</a>
            <span class="edi-status-pill" title="Live System Status">
                <span class="edi-status-dot {dot_class}"></span>
                <span>{html.escape(status_label)}</span>
            </span>
        </div>
    </nav>
    """)


def render_hero_left() -> str:
    """Renders the Hero left column copy and CTAs."""
    return _clean_html(f"""
    <div id="top" style="padding-top: 0.5rem;">
        <div class="edi-hero-eyebrow">
            {ICONS["shield"]}
            <span>AI-Powered Document Intelligence</span>
        </div>
        <h1 class="edi-hero-title">
            Your Documents. Your Knowledge. <span class="edi-hero-accent">One Intelligent Assistant.</span>
        </h1>
        <p class="edi-hero-desc">
            Transform your documents into searchable knowledge. Upload your PDFs, ask questions in natural language, and get accurate, context-aware answers backed by your original sources.
        </p>
        <div class="edi-cta-row">
            <a href="#workspace" class="edi-btn-primary">Start Exploring Documents</a>
            <a href="#how-it-works" class="edi-btn-secondary">How It Works</a>
        </div>
    </div>
    """)


def render_hero_preview() -> str:
    """Renders the realistic right-side product interface preview."""
    return _clean_html(f"""
    <div class="edi-preview-shell">
        <div class="edi-preview-topbar">
            <span>Workspace Preview</span>
            <span class="edi-badge badge-green">Indexed &amp; Ready</span>
        </div>
        <div class="edi-preview-body">
            <div class="edi-preview-doc-bar" style="gap:0.75rem;">
                <span style="display:inline-flex;align-items:center;gap:6px;font-weight:600;color:#0F172A;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">
                    <span style="color:#2563EB;display:inline-flex;flex-shrink:0;">{ICONS["file_text"]}</span>
                    <span style="overflow:hidden;text-overflow:ellipsis;">Annual_Compliance_Report.pdf</span>
                </span>
                <span style="color:#64748B;font-size:0.75rem;white-space:nowrap;flex-shrink:0;">PDF • Source Grounded</span>
            </div>
            <div class="edi-preview-q">
                What are the primary data retention requirements outlined in Section 4?
            </div>
            <div class="edi-preview-a">
                According to Section 4, enterprise audit logs and customer transaction records must be retained for a minimum of <strong>7 years</strong> in encrypted, immutable storage, with quarterly integrity verification.
                <div class="edi-preview-cite">
                    {ICONS["book_open"]}
                    <span>Source: Annual_Compliance_Report.pdf • Page 12</span>
                </div>
            </div>
        </div>
    </div>
    """)


def format_file_size(size_bytes: int) -> str:
    """Formats file size in KB or MB."""
    if size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.1f} KB"
    return f"{size_bytes / (1024 * 1024):.2f} MB"


def render_document_list(files_info: list, processing_status: str = "Waiting to process") -> str:
    """Renders a clean enterprise document list for uploaded PDFs."""
    status_badge_map = {
        "Waiting to process": ("badge-amber", "Waiting to process"),
        "Extracting content": ("badge-blue", "Extracting content"),
        "Generating embeddings": ("badge-blue", "Generating embeddings"),
        "Indexing documents": ("badge-blue", "Indexing documents"),
        "Ready to chat": ("badge-green", "Ready to chat"),
        "Processing failed": ("badge-red", "Processing failed"),
    }
    badge_cls, badge_text = status_badge_map.get(processing_status, ("badge-gray", processing_status))

    rows_html = []
    for f in files_info:
        safe_name = html.escape(f["name"])
        size_str = format_file_size(f["size"])
        rows_html.append(
            f"""
            <div class="edi-doc-row">
                <div class="edi-doc-info">
                    <div class="edi-doc-icon">{ICONS["file_text"]}</div>
                    <div style="min-width:0;">
                        <div class="edi-doc-name" title="{safe_name}">{safe_name}</div>
                        <div class="edi-doc-meta">PDF Document • {size_str}</div>
                    </div>
                </div>
                <div class="edi-doc-badges">
                    <span class="edi-badge badge-gray">Uploaded</span>
                    <span class="edi-badge {badge_cls}">{html.escape(badge_text)}</span>
                </div>
            </div>
            """
        )

    return _clean_html(f"""
    <div class="edi-doc-list">
        <div class="edi-doc-list-header">
            <span>Selected Documents ({len(files_info)})</span>
            <span>Status</span>
        </div>
        {"".join(rows_html)}
    </div>
    """)


def render_system_status_card(
    engine_ready: bool,
    processing_state: str,
    vector_ready: bool,
    doc_count: int,
) -> str:
    """Renders the compact sidebar system-status card using real application state."""
    engine_dot = "dot-green" if engine_ready else "dot-red"
    engine_text = "Operational" if engine_ready else "Unavailable"

    if processing_state in ("Extracting content", "Generating embeddings", "Indexing documents"):
        proc_dot = "dot-amber"
    elif processing_state == "Ready to chat":
        proc_dot = "dot-green"
    elif processing_state == "Processing failed":
        proc_dot = "dot-red"
    else:
        proc_dot = "dot-gray"

    vec_dot = "dot-green" if vector_ready else "dot-gray"
    vec_text = "Active (In-Memory)" if vector_ready else "Uninitialized"

    overall_badge = (
        '<span class="edi-badge badge-green">Operational</span>'
        if vector_ready
        else '<span class="edi-badge badge-gray">Standby</span>'
    )

    inactive_hint = ""
    if not vector_ready:
        inactive_hint = """
        <div style="margin-top:0.7rem;padding-top:0.65rem;border-top:1px solid #E2E8F0;font-size:0.76rem;color:#64748B;line-height:1.45;">
            Upload one or more PDF files in the workspace and click <strong>Process Documents</strong> to initialize your knowledge base.
        </div>
        """

    return _clean_html(f"""
    <div class="edi-sys-card">
        <div class="edi-sys-header">
            <span class="edi-sys-title">System Status</span>
            {overall_badge}
        </div>
        <div class="edi-sys-row">
            <span class="edi-sys-label">AI Engine</span>
            <span class="edi-sys-val"><span class="edi-status-dot {engine_dot}"></span>{engine_text}</span>
        </div>
        <div class="edi-sys-row">
            <span class="edi-sys-label">Processing</span>
            <span class="edi-sys-val"><span class="edi-status-dot {proc_dot}"></span>{html.escape(processing_state)}</span>
        </div>
        <div class="edi-sys-row">
            <span class="edi-sys-label">Vector Store</span>
            <span class="edi-sys-val"><span class="edi-status-dot {vec_dot}"></span>{vec_text}</span>
        </div>
        <div class="edi-sys-row">
            <span class="edi-sys-label">Indexed Docs</span>
            <span class="edi-sys-val">{doc_count}</span>
        </div>
        {inactive_hint}
    </div>
    """)


def render_not_found_card() -> str:
    """Renders the clean Information Not Found notice."""
    return _clean_html(f"""
    <div class="edi-not-found-card">
        <div class="edi-not-found-icon">{ICONS["info"]}</div>
        <div>
            <div class="edi-not-found-title">Information Not Found</div>
            <p class="edi-not-found-body">
                Detail not found in the given document for your question. Try asking a different question related to your uploaded documents.
            </p>
        </div>
    </div>
    """)


def render_citation_card(filename: str, pages_str: str) -> str:
    """Renders a single source citation card."""
    safe_name = html.escape(filename)
    safe_pages = html.escape(pages_str)
    return _clean_html(f"""
    <div class="edi-citation-card">
        <div class="edi-citation-file" title="{safe_name}">
            <span style="color:#2563EB;display:inline-flex;flex-shrink:0;">{ICONS["file_text"]}</span>
            <span style="overflow:hidden;text-overflow:ellipsis;">{safe_name}</span>
        </div>
        <div class="edi-citation-page">{safe_pages}</div>
    </div>
    """)


def render_how_it_works_and_support() -> str:
    """Renders the Documentation (How It Works) and Help & Support sections."""
    return _clean_html(f"""
    <div id="how-it-works" class="edi-section-header" style="margin-top: 3rem;">
        <h2 class="edi-section-title">How It Works</h2>
        <p class="edi-section-desc">A transparent, source-grounded RAG pipeline built for accuracy and auditability.</p>
    </div>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:1rem;margin-bottom:2rem;">
        <div class="edi-info-card">
            <div class="edi-step-num">1</div>
            <div style="font-weight:600;font-size:0.95rem;color:#0F172A;margin-bottom:0.35rem;">Upload PDF Documents</div>
            <div style="font-size:0.85rem;color:#64748B;line-height:1.55;">
                Select one or multiple PDF files (up to 200 MB per file). Text is extracted locally per page with source metadata preserved.
            </div>
        </div>
        <div class="edi-info-card">
            <div class="edi-step-num">2</div>
            <div style="font-weight:600;font-size:0.95rem;color:#0F172A;margin-bottom:0.35rem;">Vector Embedding &amp; Indexing</div>
            <div style="font-size:0.85rem;color:#64748B;line-height:1.55;">
                Documents are partitioned into semantic chunks, embedded using Gemini embeddings, and indexed in an in-memory vector store.
            </div>
        </div>
        <div class="edi-info-card">
            <div class="edi-step-num">3</div>
            <div style="font-weight:600;font-size:0.95rem;color:#0F172A;margin-bottom:0.35rem;">Grounded Q&amp;A with Citations</div>
            <div style="font-size:0.85rem;color:#64748B;line-height:1.55;">
                Every question retrieves the most relevant passages and generates answers strictly from your documents with page citations.
            </div>
        </div>
    </div>

    <div id="help-support" style="background-color:#FFFFFF;border:1px solid #E2E8F0;border-radius:10px;padding:1.25rem 1.5rem;margin-top:1.5rem;">
        <div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:1rem;">
            <div>
                <div style="font-weight:700;font-size:0.95rem;color:#0F172A;margin-bottom:0.2rem;">Help &amp; Support</div>
                <div style="font-size:0.84rem;color:#64748B;">
                    Ensure uploaded PDFs contain selectable text (not scanned images only). Responses are strictly bounded to your uploaded documents.
                </div>
            </div>
            <div style="font-size:0.8rem;color:#64748B;font-weight:500;">
                Enterprise Document Intelligence
            </div>
        </div>
    </div>
    """)
