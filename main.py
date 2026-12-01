"""
ScamShield AI: TrustLens
AI-Powered Cybersecurity Platform & Phishing Intelligence
Author: ScamShield AI Team
Framework: Streamlit
"""

import io
import re
import sys
import time
import urllib.parse
import traceback
from datetime import datetime
from pathlib import Path

import streamlit as st

# ─────────────────────────────────────────────────────────────────────────────
# 1. PAGE CONFIGURATION
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ScamShield AI | Smart Phishing Email and Message Detection System",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────────────────────────────────────
# 2. CYBERSECURITY SAAS DESIGN SYSTEM (DARK NAVY THEME)
# ─────────────────────────────────────────────────────────────────────────────
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');

    :root {
        --bg-main: #060c18;
        --bg-surface: #0b1528;
        --bg-surface-elevated: #101d36;
        --bg-card: rgba(16, 29, 54, 0.75);
        --bg-card-hover: rgba(22, 39, 72, 0.9);
        
        --accent-cyan: #00f0ff;
        --accent-blue: #3b82f6;
        --accent-teal: #00e5a3;
        --accent-purple: #8b5cf6;
        
        --danger-red: #ef4444;
        --danger-glow: rgba(239, 68, 68, 0.35);
        --warning-amber: #f59e0b;
        --warning-glow: rgba(245, 158, 11, 0.35);
        --success-emerald: #10b981;
        --success-glow: rgba(16, 185, 129, 0.35);
        
        --text-headline: #ffffff;
        --text-body: #e2e8f0;
        --text-muted: #94a3b8;
        --text-faint: #64748b;
        
        --border-subtle: rgba(59, 130, 246, 0.18);
        --border-bright: rgba(0, 240, 255, 0.35);
        --radius-lg: 16px;
        --radius-md: 10px;
    }

    /* Reset and Global Styles */
    html, body, [data-testid="stAppViewContainer"] {
        background-color: var(--bg-main) !important;
        background-image: 
            radial-gradient(circle at 15% 10%, rgba(59, 130, 246, 0.08) 0%, transparent 40%),
            radial-gradient(circle at 85% 80%, rgba(139, 92, 246, 0.08) 0%, transparent 45%),
            radial-gradient(circle at 50% 50%, rgba(0, 240, 255, 0.04) 0%, transparent 60%) !important;
        background-attachment: fixed !important;
        color: var(--text-body) !important;
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif !important;
    }

    [data-testid="stHeader"] { display: none !important; }
    footer { display: none !important; }
    [data-testid="block-container"] {
        padding-top: 1.5rem !important;
        padding-bottom: 4rem !important;
        max-width: 1240px !important;
    }

    /* Top Brand Bar */
    .pg-brand-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 0.8rem 1.4rem;
        background: rgba(11, 21, 40, 0.85);
        backdrop-filter: blur(16px);
        border: 1px solid var(--border-subtle);
        border-radius: var(--radius-lg);
        margin-bottom: 1.5rem;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
    }
    .pg-brand-logo-group {
        display: flex;
        align-items: center;
        gap: 12px;
    }
    .pg-brand-icon-box {
        width: 42px;
        height: 42px;
        background: linear-gradient(135deg, #00f0ff, #3b82f6);
        border-radius: 10px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.4rem;
        box-shadow: 0 0 20px rgba(0, 240, 255, 0.4);
    }
    .pg-brand-name {
        font-size: 1.3rem;
        font-weight: 800;
        letter-spacing: -0.5px;
        color: #ffffff;
        margin: 0;
    }
    .pg-brand-name span {
        background: linear-gradient(135deg, #00f0ff, #38bdf8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .pg-brand-tagline {
        font-size: 0.78rem;
        color: var(--text-muted);
        letter-spacing: 0.2px;
        margin: 0;
    }
    .pg-badge-trustlens {
        background: rgba(0, 240, 255, 0.1);
        border: 1px solid rgba(0, 240, 255, 0.3);
        color: var(--accent-cyan);
        padding: 6px 14px;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 700;
        letter-spacing: 0.5px;
        text-transform: uppercase;
        display: flex;
        align-items: center;
        gap: 6px;
    }

    /* Hero Section */
    .pg-hero-container {
        text-align: center;
        padding: 3.5rem 1.5rem 2.8rem;
        background: linear-gradient(180deg, rgba(16, 29, 54, 0.6) 0%, rgba(11, 21, 40, 0.3) 100%);
        border: 1px solid var(--border-subtle);
        border-radius: var(--radius-lg);
        margin-bottom: 2rem;
        position: relative;
        overflow: hidden;
    }
    .pg-hero-badge {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        padding: 6px 16px;
        background: rgba(59, 130, 246, 0.12);
        border: 1px solid rgba(59, 130, 246, 0.3);
        border-radius: 30px;
        font-size: 0.78rem;
        font-weight: 700;
        color: #60a5fa;
        letter-spacing: 0.8px;
        text-transform: uppercase;
        margin-bottom: 1.2rem;
    }
    .pg-hero-title {
        font-size: clamp(2rem, 3.8vw, 3.4rem);
        font-weight: 800;
        line-height: 1.18;
        color: #ffffff;
        letter-spacing: -1px;
        margin-bottom: 1.2rem;
    }
    .pg-hero-title .gradient-text {
        background: linear-gradient(135deg, #00f0ff 0%, #38bdf8 50%, #818cf8 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .pg-hero-desc {
        font-size: 1.12rem;
        color: var(--text-muted);
        max-width: 720px;
        margin: 0 auto 2rem;
        line-height: 1.6;
    }
    .pg-stats-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 1.2rem;
        margin-top: 2.2rem;
        padding-top: 2rem;
        border-top: 1px solid rgba(255, 255, 255, 0.08);
    }
    .pg-stat-card {
        background: rgba(11, 21, 40, 0.6);
        padding: 1.2rem;
        border-radius: var(--radius-md);
        border: 1px solid rgba(59, 130, 246, 0.12);
    }
    .pg-stat-val {
        font-size: 1.8rem;
        font-weight: 800;
        color: #ffffff;
        font-family: 'JetBrains Mono', monospace;
    }
    .pg-stat-lbl {
        font-size: 0.82rem;
        color: var(--text-muted);
        margin-top: 4px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }

    /* Cards */
    .pg-card {
        background: var(--bg-card);
        border: 1px solid var(--border-subtle);
        border-radius: var(--radius-lg);
        padding: 1.8rem;
        margin-bottom: 1.6rem;
        backdrop-filter: blur(12px);
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
        transition: transform 0.2s ease, border-color 0.2s ease;
    }
    .pg-card:hover {
        border-color: rgba(59, 130, 246, 0.35);
    }
    .pg-card-header {
        display: flex;
        align-items: center;
        gap: 12px;
        margin-bottom: 1.4rem;
        padding-bottom: 1rem;
        border-bottom: 1px solid rgba(255, 255, 255, 0.06);
    }
    .pg-card-title {
        font-size: 1.35rem;
        font-weight: 700;
        color: #ffffff;
        margin: 0;
    }
    .pg-card-subtitle {
        font-size: 0.88rem;
        color: var(--text-muted);
        margin-top: 2px;
    }

    /* Verdict Boxes */
    .verdict-box-phish {
        background: linear-gradient(135deg, rgba(239, 68, 68, 0.15), rgba(185, 28, 28, 0.22));
        border: 1.5px solid var(--danger-red);
        border-radius: var(--radius-md);
        padding: 1.4rem 1.6rem;
        margin-bottom: 1.4rem;
        box-shadow: 0 0 25px var(--danger-glow);
    }
    .verdict-box-safe {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.15), rgba(5, 150, 105, 0.22));
        border: 1.5px solid var(--success-emerald);
        border-radius: var(--radius-md);
        padding: 1.4rem 1.6rem;
        margin-bottom: 1.4rem;
        box-shadow: 0 0 25px var(--success-glow);
    }
    .verdict-title {
        font-size: 1.4rem;
        font-weight: 800;
        margin: 0 0 6px 0;
        display: flex;
        align-items: center;
        gap: 10px;
    }
    .verdict-sub {
        font-size: 0.92rem;
        color: var(--text-body);
        margin: 0;
    }

    /* Warning Items */
    .warning-item {
        background: rgba(16, 29, 54, 0.7);
        border-left: 4px solid var(--warning-amber);
        border-radius: 6px;
        padding: 1rem 1.2rem;
        margin-bottom: 0.8rem;
        border-top: 1px solid rgba(255, 255, 255, 0.04);
        border-right: 1px solid rgba(255, 255, 255, 0.04);
        border-bottom: 1px solid rgba(255, 255, 255, 0.04);
    }
    .warning-item-high {
        border-left-color: var(--danger-red);
        background: rgba(239, 68, 68, 0.07);
    }
    .warning-item-med {
        border-left-color: var(--warning-amber);
        background: rgba(245, 158, 11, 0.07);
    }
    .warning-item-low {
        border-left-color: #38bdf8;
        background: rgba(56, 189, 248, 0.07);
    }

    .pill-tag {
        display: inline-block;
        background: rgba(0, 240, 255, 0.12);
        color: var(--accent-cyan);
        padding: 2px 8px;
        border-radius: 4px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.82rem;
        margin: 2px;
    }

    /* Status banner */
    .pg-status-pill {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        padding: 8px 16px;
        border-radius: 8px;
        font-size: 0.85rem;
        margin-bottom: 1.2rem;
    }
    .pg-status-active {
        background: rgba(16, 185, 129, 0.12);
        border: 1px solid rgba(16, 185, 129, 0.3);
        color: #6ee7b7;
    }
    .pg-status-warning {
        background: rgba(245, 158, 11, 0.12);
        border: 1px solid rgba(245, 158, 11, 0.3);
        color: #fcd34d;
    }

    /* Custom Navigation Buttons */
    div[data-testid="stRadio"] > div {
        background: rgba(11, 21, 40, 0.95) !important;
        padding: 6px !important;
        border-radius: 12px !important;
        border: 1px solid var(--border-subtle) !important;
        gap: 4px !important;
    }
    div[data-testid="stRadio"] label {
        color: var(--text-muted) !important;
        font-weight: 600 !important;
        border-radius: 8px !important;
        padding: 6px 14px !important;
    }
    div[data-testid="stRadio"] label[data-checked="true"] {
        background: linear-gradient(135deg, rgba(59, 130, 246, 0.3), rgba(0, 240, 255, 0.2)) !important;
        color: #ffffff !important;
        border: 1px solid var(--border-bright) !important;
    }

    /* Streamlit widgets overrides */
    .stTextArea textarea {
        background-color: #081120 !important;
        color: #f8fafc !important;
        border: 1px solid var(--border-subtle) !important;
        border-radius: var(--radius-md) !important;
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 0.92rem !important;
    }
    .stTextArea textarea:focus {
        border-color: var(--accent-cyan) !important;
        box-shadow: 0 0 15px rgba(0, 240, 255, 0.25) !important;
    }

    .stTextInput input {
        background-color: #081120 !important;
        color: #f8fafc !important;
        border: 1px solid var(--border-subtle) !important;
        border-radius: var(--radius-md) !important;
        font-family: 'JetBrains Mono', monospace !important;
    }
    .stTextInput input:focus {
        border-color: var(--accent-cyan) !important;
        box-shadow: 0 0 15px rgba(0, 240, 255, 0.25) !important;
    }

    /* Metric cards in Dataset Lab */
    .metric-container {
        background: rgba(11, 21, 40, 0.8);
        border: 1px solid var(--border-subtle);
        border-radius: var(--radius-md);
        padding: 1.2rem;
        text-align: center;
    }
    .metric-number {
        font-size: 2rem;
        font-weight: 800;
        font-family: 'JetBrains Mono', monospace;
        color: #ffffff;
    }
    .metric-caption {
        font-size: 0.8rem;
        color: var(--text-muted);
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ─────────────────────────────────────────────────────────────────────────────
# 3. MODEL LOADING & RUNTIME SAFETY
# ─────────────────────────────────────────────────────────────────────────────
MODEL_PATH = Path(__file__).resolve().parent / "phishguard_model.pkl"

model = None
model_error = None
sklearn_version = "Unknown"
training_version = "1.6.1"

try:
    import joblib
    import sklearn
    sklearn_version = sklearn.__version__
    
    if MODEL_PATH.exists():
        model = joblib.load(MODEL_PATH)
    else:
        model_error = f"Model file not found at: {MODEL_PATH}"
except ModuleNotFoundError as e:
    model_error = f"Missing library: {e.name}. Install with: pip install scikit-learn joblib"
except Exception as e:
    raw_tb = traceback.format_exc()
    model_error = (
        f"Unable to load ML model. Technical details:\n{raw_tb}\n\n"
        "Note: scikit-learn binary C-extensions may be restricted by local Windows AppLocker policy. "
        "The application will seamlessly operate in TrustLens Rule & Structural Inspection mode."
    )

# ─────────────────────────────────────────────────────────────────────────────
# 4. TRUSTLENS DETECTION ENGINE (RULE-BASED EXPLAINER)
# ─────────────────────────────────────────────────────────────────────────────
def explain_message(message: str) -> list[dict]:
    """
    Examines message text for actionable social engineering red flags.
    Returns structured explanation objects with matched phrases and risk rationale.
    """
    text = message.lower()
    findings = []

    # 1. Urgent & Account Coercion
    urgency_patterns = [
        "urgent", "immediately", "act now", "action required", "critical update",
        "account suspended", "suspended", "account blocked", "blocked immediately",
        "within 24 hours", "24 hours", "expires today", "final notice", "immediate response"
    ]
    matched_urgency = [w for w in urgency_patterns if w in text]
    if matched_urgency:
        findings.append({
            "category": "Urgency & Threat Coercion",
            "label": "⚠️ High Pressure & Coercive Urgency",
            "matched": matched_urgency,
            "detail": "Attackers induce panic with artificial deadlines and threats of account suspension to bypass critical thinking.",
            "severity": "high",
            "recommendation": "Never rush. Legitimate institutions give reasonable notice and never demand immediate action under duress."
        })

    # 2. Credential & Financial Harvesting
    credential_patterns = [
        "password", "one-time password", "otp", "pin", "cvv", "bank details",
        "credit card", "debit card", "verify your account", "confirm your identity",
        "enter your credentials", "update payment", "aadhaar", "pan card", "social security"
    ]
    matched_creds = [w for w in credential_patterns if w in text]
    if matched_creds:
        findings.append({
            "category": "Credential Harvesting",
            "label": "🚨 Solicitation of Sensitive Data",
            "matched": matched_creds,
            "detail": "Explicit requests for passwords, OTPs, or financial tokens. Legitimate companies never request credentials via message.",
            "severity": "high",
            "recommendation": "Never send passwords or OTPs. Official entities will never ask you to disclose authentication secrets."
        })

    # 3. Lures, Prizes & Unsolicited Rewards
    reward_patterns = [
        "won a prize", "you have won", "you won", "free prize", "claim reward",
        "lottery", "lucky winner", "gift card", "crypto bonus", "free iphone",
        "cash reward", "unclaimed funds", "congratulations! you were selected"
    ]
    matched_rewards = [w for w in reward_patterns if w in text]
    if matched_rewards:
        findings.append({
            "category": "Baiting & Fake Rewards",
            "label": "🎁 Unrealistic Incentive / Prize Lure",
            "matched": matched_rewards,
            "detail": "Unexpected lottery wins and extravagant rewards are classic baiting mechanisms designed to extract fees or data.",
            "severity": "high",
            "recommendation": "If you didn't enter a contest, you didn't win. Do not click links to claim unverified prizes."
        })

    # 4. High-Value Brand / Institution Impersonation
    brand_patterns = [
        "paypal", "amazon", "microsoft", "google", "apple", "netflix", "fedex", "dhl",
        "sbi", "hdfc", "icici", "axis bank", "rbi", "income tax", "irs", "gov", "helpdesk"
    ]
    matched_brands = [w for w in brand_patterns if w in text]
    if matched_brands:
        findings.append({
            "category": "Brand Impersonation",
            "label": "🏦 Target Brand / Authority Mention",
            "matched": matched_brands,
            "detail": "Well-known bank or tech brand names detected. Phishers impersonate trusted services to deceive users.",
            "severity": "medium",
            "recommendation": "Navigate directly to the official domain via your browser bookmarks, never via links in unsolicited messages."
        })

    # 5. Suspicious Embedded Hyperlinks
    urls_found = re.findall(r"https?://\S+|www\.\S+", text)
    if urls_found:
        findings.append({
            "category": "Embedded Links",
            "label": "🔗 Embedded Web Hyperlink Detected",
            "matched": urls_found[:3],
            "detail": f"Found {len(urls_found)} link(s). Fraudulent messages use links to funnel victims to deceptive clone pages.",
            "severity": "medium",
            "recommendation": "Hover over links to verify their true destination, or inspect them in our dedicated URL Inspector."
        })

    # 6. Malicious Attachment / Download Bait
    attachment_patterns = [
        ".exe", ".zip", ".rar", ".scr", ".iso", "download attachment",
        "see attached invoice", "open attached", "payment_receipt.pdf"
    ]
    matched_attachments = [w for w in attachment_patterns if w in text]
    if matched_attachments:
        findings.append({
            "category": "Attachment Vectors",
            "label": "📎 Potential Malware Attachment Prompt",
            "matched": matched_attachments,
            "detail": "Prompts to download or extract compressed/executable files often deploy infostealers or ransomware.",
            "severity": "high",
            "recommendation": "Do not open attachments from unexpected or unverified senders. Scan files with an antivirus."
        })

    # 7. Stylistic Anomalies (Excessive CAPS / Punctuation)
    caps_count = sum(1 for c in message if c.isupper())
    caps_ratio = caps_count / max(len(message), 1)
    exclamations = message.count("!")
    if caps_ratio > 0.28 or exclamations >= 3:
        findings.append({
            "category": "Formatting Anomaly",
            "label": "📢 Aggressive Styling & Over-Capitalization",
            "matched": [f"{caps_ratio:.0%} CAPS", f"{exclamations} exclamation marks"],
            "detail": "High proportion of capital letters and exclamation marks indicates aggressive pressure tactics.",
            "severity": "low",
            "recommendation": "Professional communication is composed calmly without frantic emphasis."
        })

    return findings

def trustlens_score(findings: list[dict]) -> tuple[int, str, str, str]:
    """
    Computes a transparent 0-100 heuristic suspicion score from detected behavioral rules.
    Returns: (score, risk_tier, color_hex, risk_summary)
    """
    score = 0
    for f in findings:
        if f["severity"] == "high":
            score += 28
        elif f["severity"] == "medium":
            score += 12
        else:
            score += 6
    
    score = min(score, 100)
    
    if score >= 65:
        return score, "HIGH RISK", "#ef4444", "High probability of social engineering or deception. Extreme caution advised."
    elif score >= 25:
        return score, "MEDIUM RISK", "#f59e0b", "Suspicious patterns detected. Verify through trusted alternative channels."
    else:
        return score, "LOW RISK", "#10b981", "Few or no behavioral red flags identified. Exercise baseline digital hygiene."

# ─────────────────────────────────────────────────────────────────────────────
# 5. URL INSPECTION ENGINE (RULE-BASED STRUCTURAL ANALYZER)
# ─────────────────────────────────────────────────────────────────────────────
def inspect_url(raw_url: str) -> dict:
    """
    Inspects URL structure, host format, subdomains, and obfuscation patterns.
    Strictly rule-based inspection; does NOT fetch or contact destination servers.
    """
    url = raw_url.strip()
    if not url.startswith(("http://", "https://")):
        url = "http://" + url  # default schema for parsing
    
    parsed = urllib.parse.urlparse(url)
    hostname = parsed.hostname or ""
    path = parsed.path or ""
    
    warnings = []
    
    # 1. Scheme Check
    if parsed.scheme == "http":
        warnings.append({
            "code": "INSECURE_SCHEME",
            "severity": "medium",
            "title": "Unencrypted HTTP Protocol",
            "detail": "Communication over plaintext HTTP is unencrypted and vulnerable to eavesdropping and interception.",
            "recommendation": "Reputable websites use HTTPS with valid TLS certificates."
        })
        
    # 2. Direct IP Address Host
    is_ip = bool(re.match(r"^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$", hostname))
    if is_ip:
        warnings.append({
            "code": "IP_HOSTNAME",
            "severity": "high",
            "title": "Raw IP Address Hostname",
            "detail": f"The host '{hostname}' is a direct IP address rather than a registered domain name. Legitimate services almost always use domain names.",
            "recommendation": "Avoid interacting with direct IP destinations unless explicitly authorized for private development."
        })
        
    # 3. Embedded Credentials / @ Symbol Trap
    if "@" in parsed.netloc:
        warnings.append({
            "code": "CREDENTIAL_TRAP",
            "severity": "high",
            "title": "Deceptive Userinfo / @ Symbol",
            "detail": "The '@' character in URLs causes browsers to treat preceding characters as username credentials, directing users to the host that follows it.",
            "recommendation": "Phishers use 'paypal.com@evil.com' to deceive users. The actual destination is the host following the @ sign."
        })

    # 4. Excessive Subdomains
    domain_parts = hostname.split(".")
    if len(domain_parts) > 4:
        warnings.append({
            "code": "EXCESSIVE_SUBDOMAINS",
            "severity": "high",
            "title": "Deep Subdomain Hierarchy",
            "detail": f"Hostname has {len(domain_parts)} parts ('{hostname}'). Attackers nest brand names in subdomains (e.g. secure.bank.com.hacker.xyz).",
            "recommendation": "Look at the very last two parts of the hostname to identify the true root domain."
        })

    # 5. Known URL Shortening Service
    shorteners = {"bit.ly", "tinyurl.com", "t.co", "is.gd", "ow.ly", "buff.ly", "rebrand.ly", "cutt.ly", "shorturl.at"}
    if any(hostname.lower() == s or hostname.lower().endswith("." + s) for s in shorteners):
        warnings.append({
            "code": "URL_SHORTENER",
            "severity": "medium",
            "title": "URL Shortener Detected",
            "detail": f"The domain '{hostname}' is an anonymity shortening service that obscures the real destination page.",
            "recommendation": "Use unshortening tools or verify sender intent before opening masked shortened links."
        })

    # 6. Suspicious Keyword Stuffing in Host or Path
    suspicious_terms = ["login", "signin", "verify", "account", "update", "security", "banking", "wallet", "support"]
    matched_terms = [t for t in suspicious_terms if t in hostname.lower() or t in path.lower()]
    if matched_terms and not any(hostname.endswith(safe) for safe in ["google.com", "microsoft.com", "apple.com", "amazon.com"]):
        warnings.append({
            "code": "KEYWORD_STUFFING",
            "severity": "medium",
            "title": "Security/Account Keywords in Path",
            "detail": f"Keywords identified: {', '.join(matched_terms)}. Attackers use these terms in paths to mimic legitimate portals.",
            "recommendation": "Verify whether the root domain officially corresponds to the service mentioned in the path."
        })

    # 7. Non-standard ports
    if parsed.port and parsed.port not in (80, 443):
        warnings.append({
            "code": "NON_STANDARD_PORT",
            "severity": "medium",
            "title": f"Non-Standard Port ({parsed.port})",
            "detail": f"Destination specifies port {parsed.port} rather than standard web ports 80/443.",
            "recommendation": "Web servers operating on atypical ports often host non-standard or unauthorized services."
        })

    # Calculate Score
    score = 0
    for w in warnings:
        score += 30 if w["severity"] == "high" else 15
    score = min(score, 100)
    
    tier = "HIGH RISK" if score >= 55 else ("MEDIUM RISK" if score >= 20 else "LOW RISK")
    tier_color = "#ef4444" if tier == "HIGH RISK" else ("#f59e0b" if tier == "MEDIUM RISK" else "#10b981")
    
    return {
        "raw_url": raw_url,
        "clean_url": url,
        "scheme": parsed.scheme,
        "hostname": hostname,
        "path": path,
        "query": parsed.query,
        "port": parsed.port,
        "warnings": warnings,
        "score": score,
        "tier": tier,
        "tier_color": tier_color
    }

# ─────────────────────────────────────────────────────────────────────────────
# 6. SESSION STATE INITIALIZATION
# ─────────────────────────────────────────────────────────────────────────────
if "active_nav" not in st.session_state:
    st.session_state["active_nav"] = "Home"

if "latest_scan" not in st.session_state:
    st.session_state["latest_scan"] = None

if "quiz_score" not in st.session_state:
    st.session_state["quiz_score"] = 0
if "quiz_attempts" not in st.session_state:
    st.session_state["quiz_attempts"] = 0

# ─────────────────────────────────────────────────────────────────────────────
# 7. BRAND HEADER & NAVIGATION BAR
# ─────────────────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="pg-brand-header">
        <div class="pg-brand-logo-group">
            <div class="pg-brand-icon-box">🛡️</div>
            <div>
                <h1 class="pg-brand-name">ScamShield <span>AI</span></h1>
                <p class="pg-brand-tagline">Smart Phishing Email and Message Detection System</p>
            </div>
        </div>
        <div class="pg-badge-trustlens">
            <span>⚡</span> TrustLens Engine Active
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Navigation Selector
nav_options = [
    "Home",
    "Email Scanner",
    "URL Inspector",
    "Dataset Lab",
    "Threat Reports",
    "Phishing Awareness"
]

nav_cols = st.columns([1, 1, 1, 1, 1, 1])
nav_icons = ["🏠", "✉️", "🔗", "📂", "🛡️", "🎓"]

selected_nav = st.radio(
    "Navigation Menu",
    options=nav_options,
    index=nav_options.index(st.session_state["active_nav"]),
    horizontal=True,
    label_visibility="collapsed",
    key="nav_radio"
)

if selected_nav != st.session_state["active_nav"]:
    st.session_state["active_nav"] = selected_nav
    st.rerun()

current_page = st.session_state["active_nav"]

# ─────────────────────────────────────────────────────────────────────────────
# 8. VIEW: HOME
# ─────────────────────────────────────────────────────────────────────────────
if current_page == "Home":
    
    # Hero Section
    st.markdown(
        """
        <div class="pg-hero-container">
            <div class="pg-hero-badge">🔒 CYBERSECURITY VERIFICATION ENGINE</div>
            <h1 class="pg-hero-title">
                Don't Trust Every Message.<br>
                <span class="gradient-text">Verify Before You Click.</span>
            </h1>
            <p class="pg-hero-desc">
                AI-powered phishing detection with transparent explanations to help you identify 
                suspicious digital communications before security breaches occur.
            </p>
            <div class="pg-stats-grid">
                <div class="pg-stat-card">
                    <div class="pg-stat-val">TF-IDF + MNB</div>
                    <div class="pg-stat-lbl">Machine Learning Core</div>
                </div>
                <div class="pg-stat-card">
                    <div class="pg-stat-val">TrustLens™</div>
                    <div class="pg-stat-lbl">Explainable AI Layer</div>
                </div>
                <div class="pg-stat-card">
                    <div class="pg-stat-val">Zero Storage</div>
                    <div class="pg-stat-lbl">100% Client-Side Privacy</div>
                </div>
                <div class="pg-stat-card">
                    <div class="pg-stat-val">Instant</div>
                    <div class="pg-stat-lbl">Real-Time Inspection</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    
    # CTA Buttons
    cta_col1, cta_col2, cta_spacer = st.columns([1.2, 1.4, 2])
    with cta_col1:
        if st.button("✉️ Scan a Message", type="primary", use_container_width=True):
            st.session_state["active_nav"] = "Email Scanner"
            st.rerun()
    with cta_col2:
        if st.button("🔍 Explore Security Features", use_container_width=True):
            st.session_state["active_nav"] = "URL Inspector"
            st.rerun()
            
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Feature Modules Grid
    st.markdown("<h3 style='color:#ffffff; font-weight:700;'>🛡️ Security Capability Suite</h3>", unsafe_allow_html=True)
    
    fcol1, fcol2, fcol3 = st.columns(3)
    with fcol1:
        st.markdown(
            """
            <div class="pg-card" style="height:100%;">
                <div style="font-size:2rem; margin-bottom:12px;">✉️</div>
                <h4 style="color:#ffffff; margin:0 0 8px;">Email & SMS Scanner</h4>
                <p style="color:#94a3b8; font-size:0.9rem; line-height:1.5;">
                    Scan deceptive text using trained Machine Learning models and detailed rule-based social engineering checks.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with fcol2:
        st.markdown(
            """
            <div class="pg-card" style="height:100%;">
                <div style="font-size:2rem; margin-bottom:12px;">🔗</div>
                <h4 style="color:#ffffff; margin:0 0 8px;">URL Structural Inspector</h4>
                <p style="color:#94a3b8; font-size:0.9rem; line-height:1.5;">
                    Analyze suspicious domain structures, raw IP patterns, deceptive subdomains, and URL shorteners safely.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with fcol3:
        st.markdown(
            """
            <div class="pg-card" style="height:100%;">
                <div style="font-size:2rem; margin-bottom:12px;">📂</div>
                <h4 style="color:#ffffff; margin:0 0 8px;">Batch Dataset Lab</h4>
                <p style="color:#94a3b8; font-size:0.9rem; line-height:1.5;">
                    Upload custom CSV datasets to evaluate model performance, calculate Precision/Recall, and export predictions.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)
    
    fcol4, fcol5, fcol6 = st.columns(3)
    with fcol4:
        st.markdown(
            """
            <div class="pg-card" style="height:100%;">
                <div style="font-size:2rem; margin-bottom:12px;">🔬</div>
                <h4 style="color:#ffffff; margin:0 0 8px;">TrustLens™ Explainability</h4>
                <p style="color:#94a3b8; font-size:0.9rem; line-height:1.5;">
                    Break through black-box AI predictions with categorized warning badges, matched words, and mitigation actions.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with fcol5:
        st.markdown(
            """
            <div class="pg-card" style="height:100%;">
                <div style="font-size:2rem; margin-bottom:12px;">🛡️</div>
                <h4 style="color:#ffffff; margin:0 0 8px;">Incident Threat Reports</h4>
                <p style="color:#94a3b8; font-size:0.9rem; line-height:1.5;">
                    Generate downloadable cybersecurity reports in Markdown and CSV formats for documentation and compliance.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with fcol6:
        st.markdown(
            """
            <div class="pg-card" style="height:100%;">
                <div style="font-size:2rem; margin-bottom:12px;">🎓</div>
                <h4 style="color:#ffffff; margin:0 0 8px;">Awareness Simulator</h4>
                <p style="color:#94a3b8; font-size:0.9rem; line-height:1.5;">
                    Practice identifying phishing indicators in realistic scenarios and explore CISA-recommended safety standards.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

# ─────────────────────────────────────────────────────────────────────────────
# 9. VIEW: EMAIL SCANNER
# ─────────────────────────────────────────────────────────────────────────────
elif current_page == "Email Scanner":
    
    st.markdown(
        """
        <div class="pg-card">
            <div class="pg-card-header">
                <div style="font-size:1.8rem;">✉️</div>
                <div>
                    <h3 class="pg-card-title">Email & Message Security Scanner</h3>
                    <div class="pg-card-subtitle">Analyze emails, SMS, or direct messages for social engineering threats</div>
                </div>
            </div>
        """,
        unsafe_allow_html=True,
    )
    
    # Engine Status Pill
    if model is not None:
        st.markdown(
            f"""
            <div class="pg-status-pill pg-status-active">
                <span>●</span> <strong>ML Model Active</strong> (scikit-learn {sklearn_version} | Training: {training_version})
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            """
            <div class="pg-status-pill pg-status-warning">
                <span>⚠️</span> <strong>Rule-Only Mode</strong> (ML Model unavailable; TrustLens rule analysis fully operational)
            </div>
            """,
            unsafe_allow_html=True,
        )
        if model_error:
            with st.expander("Technical Model Diagnostics", expanded=False):
                st.code(model_error)
    
    # Quick Load Test Presets
    st.markdown("<p style='font-size:0.85rem; color:#94a3b8; margin-bottom:6px;'>⚡ Quick-Load Test Samples:</p>", unsafe_allow_html=True)
    pcol1, pcol2, pcol3, pcol4 = st.columns(4)
    preset_text = ""
    
    with pcol1:
        if st.button("🚨 Urgent Bank Alert", use_container_width=True):
            preset_text = "URGENT: Your HDFC Bank account has been temporarily suspended due to unauthorized login attempts. Click immediately to verify your identity and enter your OTP: http://hdfc-security-verify.net/login"
    with pcol2:
        if st.button("🎁 Lottery / Prize Lure", use_container_width=True):
            preset_text = "Congratulations! You won a $1,000 Amazon Gift Card in our annual customer lottery. Claim your reward within 24 hours at http://amzn-rewards-claim.xyz before it expires!"
    with pcol3:
        if pcol3.button("📦 Package Delivery SMS", use_container_width=True):
            preset_text = "FedEx Notice: Package #93821 delivery failed due to incorrect address. Action required: Update payment details and pay $1.99 redelivery fee at http://bit.ly/fedx-track-now"
    with pcol4:
        if st.button("✅ Genuine Team Invite", use_container_width=True):
            preset_text = "Hi team, please find the agenda for tomorrow's sprint planning meeting attached. Let me know if you have any questions before 3 PM. Best regards, Sarah."

    message_input = st.text_area(
        label="Email or Message Body:",
        value=preset_text if preset_text else "",
        height=200,
        placeholder="Paste full email headers, message body, or SMS text here for instant verification...",
        key="email_scanner_input"
    )
    
    btn_col1, btn_col2, btn_spacer = st.columns([1.2, 0.8, 2.5])
    with btn_col1:
        analyze_clicked = st.button("🔍 Analyze Message", type="primary", use_container_width=True)
    with btn_col2:
        clear_clicked = st.button("✕ Clear", use_container_width=True)
        
    if clear_clicked:
        st.session_state["email_scanner_input"] = ""
        st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)  # Close card

    if analyze_clicked:
        if not message_input.strip():
            st.warning("⚠️ Please provide message text before analyzing.")
        else:
            # 1. Machine Learning Inference
            ml_verdict = None
            ml_confidence = None
            
            if model is not None:
                try:
                    pred_raw = model.predict([message_input])[0]
                    if str(pred_raw).lower() in ("1", "spam", "phishing", "phish", "true"):
                        ml_verdict = "Phishing"
                    else:
                        ml_verdict = "Legitimate"
                        
                    if hasattr(model, "predict_proba"):
                        probs = model.predict_proba([message_input])[0]
                        ml_confidence = max(probs)
                except Exception as ex:
                    st.error(f"Prediction error encountered: {ex}")
                    ml_verdict = None

            # 2. TrustLens Rule Analysis
            findings = explain_message(message_input)
            t_score, t_tier, t_color, t_summary = trustlens_score(findings)

            # Save to Session State for Threat Report
            st.session_state["latest_scan"] = {
                "id": f"TR-{datetime.now().strftime('%Y%m%d-%H%M%S')}",
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S UTC"),
                "message": message_input,
                "ml_verdict": ml_verdict or "Model Unavailable",
                "ml_confidence": ml_confidence,
                "trustlens_score": t_score,
                "trustlens_tier": t_tier,
                "findings": findings
            }

            st.markdown("---")
            
            # ── SECTION: VERDICT DISPLAY ──
            if ml_verdict == "Phishing":
                conf_str = f" · Confidence: <strong>{ml_confidence:.1%}</strong>" if ml_confidence else ""
                st.markdown(
                    f"""
                    <div class="verdict-box-phish">
                        <div class="verdict-title" style="color:#ef4444;">
                            <span>🚨</span> VERDICT: PHISHING / SUSPICIOUS THREAT DETECTED
                        </div>
                        <p class="verdict-sub">
                            The Machine Learning engine flagged this message as malicious.{conf_str}
                            Do not open links, download files, or respond with personal data.
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            elif ml_verdict == "Legitimate":
                conf_str = f" · Confidence: <strong>{ml_confidence:.1%}</strong>" if ml_confidence else ""
                st.markdown(
                    f"""
                    <div class="verdict-box-safe">
                        <div class="verdict-title" style="color:#10b981;">
                            <span>✅</span> VERDICT: APPEARS LEGITIMATE
                        </div>
                        <p class="verdict-sub">
                            Machine learning classification indicates typical legitimate messaging patterns.{conf_str}
                            Always review the TrustLens behavioral signals below.
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            else:
                st.markdown(
                    """
                    <div class="pg-card" style="border-left:4px solid #38bdf8;">
                        <h4 style="color:#38bdf8; margin:0 0 6px;">ℹ️ Rule-Based Assessment Only</h4>
                        <p style="margin:0; font-size:0.92rem; color:#94a3b8;">
                            ML classification is currently disabled. Relying on behavioral TrustLens rule analysis.
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            # ── SECTION: TRUSTLENS EXPLAINABILITY ──
            st.markdown(
                f"""
                <div class="pg-card">
                    <div class="pg-card-header">
                        <div style="font-size:1.6rem;">🔬</div>
                        <div>
                            <h3 class="pg-card-title">TrustLens™ – Why Was This Flagged?</h3>
                            <div class="pg-card-subtitle">Transparent heuristic breakdown of behavioral indicators</div>
                        </div>
                    </div>
                    <div style="display:flex; align-items:baseline; gap:16px; margin-bottom:12px;">
                        <span style="font-size:3rem; font-weight:800; font-family:'JetBrains Mono'; color:{t_color};">{t_score}</span>
                        <span style="font-size:1.2rem; color:#94a3b8;">/ 100</span>
                        <span style="background:{t_color}22; color:{t_color}; border:1px solid {t_color}; padding:4px 12px; border-radius:20px; font-weight:700; font-size:0.85rem;">
                            {t_tier}
                        </span>
                    </div>
                    <p style="color:#cbd5e1; font-size:0.95rem; margin-bottom:1.2rem;">
                        <strong>Assessment:</strong> {t_summary}
                    </p>
                    <p style="font-size:0.8rem; color:#64748b; font-style:italic;">
                        Note: The TrustLens score is an explainable heuristic metric derived from rule matches. It is not an empirical probability rating.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

            # ── SECTION: WARNING SIGNS BREAKDOWN ──
            st.markdown("<h4 style='color:#ffffff; margin-top:1.5rem;'>⚠️ Detected Social Engineering Flags</h4>", unsafe_allow_html=True)
            
            if not findings:
                st.markdown(
                    """
                    <div class="warning-item warning-item-low">
                        <strong style="color:#38bdf8;">✅ No Rule-Based Red Flags Detected</strong><br>
                        <span style="font-size:0.88rem; color:#94a3b8;">
                            Message does not match known urgency, credential harvesting, or reward bait rules. Exercise standard caution with unexpected senders.
                        </span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            else:
                for f in findings:
                    sev_class = "warning-item-high" if f["severity"] == "high" else ("warning-item-med" if f["severity"] == "medium" else "warning-item-low")
                    badge_color = "#ef4444" if f["severity"] == "high" else ("#f59e0b" if f["severity"] == "medium" else "#38bdf8")
                    pills_html = "".join([f"<span class='pill-tag'>{w}</span>" for w in f["matched"]])
                    
                    st.markdown(
                        f"""
                        <div class="warning-item {sev_class}">
                            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
                                <strong style="color:#ffffff; font-size:1rem;">{f['label']}</strong>
                                <span style="background:{badge_color}22; color:{badge_color}; border:1px solid {badge_color}55; padding:2px 8px; border-radius:4px; font-size:0.75rem; font-weight:700;">
                                    {f['severity'].upper()}
                                </span>
                            </div>
                            <div style="margin-bottom:8px;">{pills_html}</div>
                            <p style="font-size:0.88rem; color:#cbd5e1; margin-bottom:6px;">
                                {f['detail']}
                            </p>
                            <div style="font-size:0.82rem; color:#6ee7b7; background:rgba(16,185,129,0.08); padding:6px 10px; border-radius:4px;">
                                💡 <strong>Action:</strong> {f['recommendation']}
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

            # Quick Action Links
            st.markdown("<br>", unsafe_allow_html=True)
            act_col1, act_col2 = st.columns(2)
            with act_col1:
                if st.button("📄 Generate Threat Report for this Scan", use_container_width=True):
                    st.session_state["active_nav"] = "Threat Reports"
                    st.rerun()
            with act_col2:
                if st.button("🔗 Check Embedded Links in URL Inspector", use_container_width=True):
                    st.session_state["active_nav"] = "URL Inspector"
                    st.rerun()

# ─────────────────────────────────────────────────────────────────────────────
# 10. VIEW: URL INSPECTOR
# ─────────────────────────────────────────────────────────────────────────────
elif current_page == "URL Inspector":
    
    st.markdown(
        """
        <div class="pg-card">
            <div class="pg-card-header">
                <div style="font-size:1.8rem;">🔗</div>
                <div>
                    <h3 class="pg-card-title">URL Structural & Deception Inspector</h3>
                    <div class="pg-card-subtitle">Examine web links for obfuscation, host traps, and phishing structural anomalies</div>
                </div>
            </div>
            <p style="font-size:0.85rem; color:#94a3b8;">
                ⚠️ <strong>Safe Structural Analysis:</strong> This tool parses and evaluates URL syntax rules safely on your computer. 
                It does <strong>NOT</strong> open, visit, or execute network connections to the target website.
            </p>
        """,
        unsafe_allow_html=True,
    )
    
    # Presets
    st.markdown("<p style='font-size:0.85rem; color:#94a3b8; margin-bottom:6px;'>⚡ Test Link Presets:</p>", unsafe_allow_html=True)
    ucol1, ucol2, ucol3, ucol4 = st.columns(4)
    preset_url = ""
    with ucol1:
        if st.button("🚨 Direct IP Host", use_container_width=True):
            preset_url = "http://192.168.1.105:8080/secure/bank/login.php"
    with ucol2:
        if st.button("🚨 Subdomain Trap", use_container_width=True):
            preset_url = "https://paypal.com.verify-accounts.security-check.xyz/signin"
    with ucol3:
        if st.button("⚠️ Shortened Mask", use_container_width=True):
            preset_url = "http://bit.ly/free-holiday-rewards-claim"
    with ucol4:
        if st.button("✅ Official CISA URL", use_container_width=True):
            preset_url = "https://www.cisa.gov/secure-our-world"

    url_input = st.text_input(
        "Enter Web Address (URL) to Inspect:",
        value=preset_url if preset_url else "",
        placeholder="https://example.com/login?token=...",
        key="url_inspector_input"
    )
    
    ubtn1, ubtn2, _ = st.columns([1.2, 0.8, 2.5])
    with ubtn1:
        inspect_clicked = st.button("🔍 Inspect URL Structure", type="primary", use_container_width=True)
    with ubtn2:
        if st.button("✕ Clear URL", use_container_width=True):
            st.session_state["url_inspector_input"] = ""
            st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)  # Close card

    if inspect_clicked:
        if not url_input.strip():
            st.warning("⚠️ Please provide a URL string to inspect.")
        else:
            res = inspect_url(url_input)
            
            st.markdown("---")
            
            # URL Score Box
            st.markdown(
                f"""
                <div class="pg-card" style="border-left: 5px solid {res['tier_color']};">
                    <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px;">
                        <div>
                            <span style="font-size:0.82rem; color:#94a3b8; text-transform:uppercase; letter-spacing:0.5px;">URL Risk Tier</span>
                            <h3 style="color:{res['tier_color']}; margin:4px 0 0; font-size:1.6rem;">{res['tier']}</h3>
                        </div>
                        <div style="text-align:right;">
                            <span style="font-size:2.4rem; font-weight:800; font-family:'JetBrains Mono'; color:{res['tier_color']};">{res['score']}</span>
                            <span style="font-size:1rem; color:#94a3b8;">/ 100</span>
                        </div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            # Structure Breakdown Table
            st.markdown("<h4 style='color:#ffffff;'>🧩 Component Anatomy</h4>", unsafe_allow_html=True)
            sc1, sc2, sc3, sc4 = st.columns(4)
            with sc1:
                st.markdown(f"<div class='metric-container'><div style='color:#38bdf8; font-weight:700;'>{res['scheme'].upper()}</div><div class='metric-caption'>Protocol</div></div>", unsafe_allow_html=True)
            with sc2:
                st.markdown(f"<div class='metric-container'><div style='color:#ffffff; font-weight:700; word-break:break-all;'>{res['hostname'] or 'N/A'}</div><div class='metric-caption'>Host / Domain</div></div>", unsafe_allow_html=True)
            with sc3:
                st.markdown(f"<div class='metric-container'><div style='color:#ffffff; font-weight:700; word-break:break-all;'>{res['path'] or '/'}</div><div class='metric-caption'>Path</div></div>", unsafe_allow_html=True)
            with sc4:
                st.markdown(f"<div class='metric-container'><div style='color:#ffffff; font-weight:700;'>{res['port'] or (443 if res['scheme']=='https' else 80)}</div><div class='metric-caption'>Port</div></div>", unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("<h4 style='color:#ffffff;'>🔎 Warning Indicators Identified</h4>", unsafe_allow_html=True)
            
            if not res["warnings"]:
                st.markdown(
                    """
                    <div class="warning-item warning-item-low">
                        <strong style="color:#10b981;">✅ Clean URL Structure</strong><br>
                        <span style="font-size:0.88rem; color:#94a3b8;">
                            No anomalous structural patterns detected (standard HTTPS protocol, recognized host syntax, no credential traps).
                        </span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            else:
                for w in res["warnings"]:
                    sev_color = "#ef4444" if w["severity"] == "high" else "#f59e0b"
                    st.markdown(
                        f"""
                        <div class="warning-item" style="border-left-color:{sev_color};">
                            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:4px;">
                                <strong style="color:#ffffff;">{w['title']}</strong>
                                <span style="color:{sev_color}; font-size:0.75rem; font-weight:700; background:{sev_color}22; padding:2px 8px; border-radius:4px;">
                                    {w['severity'].upper()}
                                </span>
                            </div>
                            <p style="font-size:0.88rem; color:#cbd5e1; margin-bottom:6px;">{w['detail']}</p>
                            <div style="font-size:0.82rem; color:#6ee7b7;">🛡️ <strong>Guidance:</strong> {w['recommendation']}</div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

            st.markdown("<hr style='border-color:rgba(255,255,255,0.06);'>", unsafe_allow_html=True)
            st.caption(
                "Disclaimer: Structural inspection analyzes URL composition and formatting heuristics. "
                "It does not verify server-side reputation, active DNS records, or external threat blacklists."
            )

# ─────────────────────────────────────────────────────────────────────────────
# 11. VIEW: DATASET LAB
# ─────────────────────────────────────────────────────────────────────────────
elif current_page == "Dataset Lab":
    
    st.markdown(
        """
        <div class="pg-card">
            <div class="pg-card-header">
                <div style="font-size:1.8rem;">📂</div>
                <div>
                    <h3 class="pg-card-title">Real Dataset Testing Lab</h3>
                    <div class="pg-card-subtitle">Batch inference, confusion matrix, and performance metrics on custom CSV datasets</div>
                </div>
            </div>
            <p style="color:#94a3b8; font-size:0.9rem;">
                Upload a structured CSV containing email/message text. The system will run every row through your trained 
                scikit-learn pipeline and compute Precision, Recall, Accuracy, and F1-score if ground-truth labels are available.
            </p>
        """,
        unsafe_allow_html=True,
    )
    
    if model is None:
        st.warning("⚠️ Machine Learning pipeline is not loaded. Batch dataset predictions require the active scikit-learn model.")
        st.markdown("</div>", unsafe_allow_html=True)
    else:
        uploaded_file = st.file_uploader("Upload CSV Dataset", type=["csv"], help="Select a CSV file containing messages")
        st.markdown("</div>", unsafe_allow_html=True)
        
        if uploaded_file is not None:
            try:
                import pandas as pd
                df_raw = pd.read_csv(uploaded_file)
                
                if df_raw.empty:
                    st.error("❌ The uploaded CSV file contains no data rows.")
                else:
                    st.success(f"✅ Successfully loaded CSV: **{len(df_raw):,}** total rows, **{len(df_raw.columns)}** columns.")
                    
                    with st.expander("👁️ Preview Dataset (First 5 Rows)", expanded=False):
                        st.dataframe(df_raw.head(), use_container_width=True)
                        
                    cols = df_raw.columns.tolist()
                    
                    sel1, sel2 = st.columns(2)
                    with sel1:
                        text_col = st.selectbox("Select Message / Text Column:", options=cols, index=0)
                    with sel2:
                        label_opts = ["— None (Predictions Only) —"] + cols
                        label_col_choice = st.selectbox("Select Actual Label Column (Optional):", options=label_opts, index=0)
                        
                    has_labels = label_col_choice != "— None (Predictions Only) —"
                    
                    if st.button("⚡ Execute Batch Classification", type="primary", use_container_width=True):
                        # Clean and prepare dataframe
                        df = df_raw[[text_col]].copy()
                        df.columns = ["message_text"]
                        
                        if has_labels:
                            df["actual_raw"] = df_raw[label_col_choice].values
                            
                        initial_len = len(df)
                        df = df.dropna(subset=["message_text"])
                        df = df[df["message_text"].astype(str).str.strip() != ""]
                        dropped_rows = initial_len - len(df)
                        
                        if df.empty:
                            st.error("Selected text column contains only empty or missing values.")
                        else:
                            if dropped_rows > 0:
                                st.info(f"ℹ️ Skipped {dropped_rows} empty or null rows.")
                                
                            with st.spinner(f"Classifying {len(df):,} records through trained pipeline..."):
                                try:
                                    texts = df["message_text"].astype(str).tolist()
                                    raw_preds = model.predict(texts)
                                    
                                    def norm_pred(p):
                                        return "Phishing" if str(p).lower() in ("1", "spam", "phishing", "phish", "true") else "Legitimate"
                                    
                                    df["Predicted Label"] = [norm_pred(p) for p in raw_preds]
                                except Exception as ex:
                                    st.error(f"Prediction failed: {ex}")
                                    st.stop()
                                    
                            # Summary Cards
                            total_rows = len(df)
                            phish_count = (df["Predicted Label"] == "Phishing").sum()
                            legit_count = (df["Predicted Label"] == "Legitimate").sum()
                            phish_pct = (phish_count / total_rows) * 100
                            
                            st.markdown("---")
                            st.markdown("<h4 style='color:#ffffff;'>📊 Prediction Distribution</h4>", unsafe_allow_html=True)
                            
                            m1, m2, m3, m4 = st.columns(4)
                            with m1:
                                st.markdown(f"<div class='metric-container'><div class='metric-number'>{total_rows:,}</div><div class='metric-caption'>Total Evaluated</div></div>", unsafe_allow_html=True)
                            with m2:
                                st.markdown(f"<div class='metric-container'><div class='metric-number' style='color:#ef4444;'>{phish_count:,}</div><div class='metric-caption'>Phishing Flagged</div></div>", unsafe_allow_html=True)
                            with m3:
                                st.markdown(f"<div class='metric-container'><div class='metric-number' style='color:#10b981;'>{legit_count:,}</div><div class='metric-caption'>Legitimate Flagged</div></div>", unsafe_allow_html=True)
                            with m4:
                                st.markdown(f"<div class='metric-container'><div class='metric-number' style='color:#00f0ff;'>{phish_pct:.1f}%</div><div class='metric-caption'>Threat Ratio</div></div>", unsafe_allow_html=True)

                            # Metric Evaluation (Labels Present)
                            if has_labels:
                                st.markdown("<br>", unsafe_allow_html=True)
                                st.markdown("<h4 style='color:#ffffff;'>📈 Supervised Model Evaluation Metrics</h4>", unsafe_allow_html=True)
                                
                                from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
                                
                                def norm_actual(v):
                                    s = str(v).strip().lower()
                                    if s in ("1", "spam", "phishing", "phish", "true"):
                                        return "Phishing"
                                    return "Legitimate"
                                
                                df["Actual Label"] = df["actual_raw"].apply(norm_actual)
                                y_true = df["Actual Label"].tolist()
                                y_pred = df["Predicted Label"].tolist()
                                
                                acc = accuracy_score(y_true, y_pred)
                                prec = precision_score(y_true, y_pred, pos_label="Phishing", zero_division=0)
                                rec = recall_score(y_true, y_pred, pos_label="Phishing", zero_division=0)
                                f1 = f1_score(y_true, y_pred, pos_label="Phishing", zero_division=0)
                                
                                em1, em2, em3, em4 = st.columns(4)
                                with em1:
                                    st.markdown(f"<div class='metric-container'><div class='metric-number' style='color:#38bdf8;'>{acc:.1%}</div><div class='metric-caption'>Accuracy</div></div>", unsafe_allow_html=True)
                                with em2:
                                    st.markdown(f"<div class='metric-container'><div class='metric-number' style='color:#a855f7;'>{prec:.1%}</div><div class='metric-caption'>Precision (Phish)</div></div>", unsafe_allow_html=True)
                                with em3:
                                    st.markdown(f"<div class='metric-container'><div class='metric-number' style='color:#00e5a3;'>{rec:.1%}</div><div class='metric-caption'>Recall (Phish)</div></div>", unsafe_allow_html=True)
                                with em4:
                                    st.markdown(f"<div class='metric-container'><div class='metric-number' style='color:#fbbf24;'>{f1:.1%}</div><div class='metric-caption'>F1-Score</div></div>", unsafe_allow_html=True)

                                # Confusion Matrix Visual Table
                                cm = confusion_matrix(y_true, y_pred, labels=["Phishing", "Legitimate"])
                                tp, fn, fp, tn = cm[0][0], cm[0][1], cm[1][0], cm[1][1]
                                
                                st.markdown("<br>", unsafe_allow_html=True)
                                st.markdown("<h4 style='color:#ffffff;'>🧮 Confusion Matrix Breakdown</h4>", unsafe_allow_html=True)
                                
                                cm_html = f"""
                                <table style="width:100%; max-width:650px; margin:auto; border-collapse:collapse; background:rgba(11,21,40,0.85); border:1px solid rgba(59,130,246,0.2); border-radius:8px; overflow:hidden;">
                                    <thead>
                                        <tr style="background:rgba(16,29,54,0.95); text-align:center;">
                                            <th style="padding:12px; color:#94a3b8; font-size:0.85rem;">ACTUAL \\ PREDICTED</th>
                                            <th style="padding:12px; color:#ef4444; font-size:0.85rem;">PREDICTED PHISHING</th>
                                            <th style="padding:12px; color:#10b981; font-size:0.85rem;">PREDICTED LEGITIMATE</th>
                                        </tr>
                                    </thead>
                                    <tbody>
                                        <tr style="border-bottom:1px solid rgba(255,255,255,0.06);">
                                            <td style="padding:12px; font-weight:700; color:#ef4444;">ACTUAL PHISHING</td>
                                            <td style="padding:12px; text-align:center; background:rgba(16,185,129,0.15); color:#10b981; font-weight:800; font-family:'JetBrains Mono'; font-size:1.2rem;">{tp} <span style="font-size:0.75rem; display:block; font-weight:normal;">True Positive</span></td>
                                            <td style="padding:12px; text-align:center; background:rgba(239,68,68,0.15); color:#ef4444; font-weight:800; font-family:'JetBrains Mono'; font-size:1.2rem;">{fn} <span style="font-size:0.75rem; display:block; font-weight:normal;">False Negative</span></td>
                                        </tr>
                                        <tr>
                                            <td style="padding:12px; font-weight:700; color:#10b981;">ACTUAL LEGITIMATE</td>
                                            <td style="padding:12px; text-align:center; background:rgba(239,68,68,0.15); color:#ef4444; font-weight:800; font-family:'JetBrains Mono'; font-size:1.2rem;">{fp} <span style="font-size:0.75rem; display:block; font-weight:normal;">False Positive</span></td>
                                            <td style="padding:12px; text-align:center; background:rgba(16,185,129,0.15); color:#10b981; font-weight:800; font-family:'JetBrains Mono'; font-size:1.2rem;">{tn} <span style="font-size:0.75rem; display:block; font-weight:normal;">True Negative</span></td>
                                        </tr>
                                    </tbody>
                                </table>
                                """
                                st.markdown(cm_html, unsafe_allow_html=True)
                            else:
                                st.info("ℹ️ Predictions computed. Provide a ground-truth label column to calculate Accuracy, Precision, Recall, and Confusion Matrix.")

                            # Display Results Table
                            st.markdown("<br>", unsafe_allow_html=True)
                            st.markdown("<h4 style='color:#ffffff;'>📋 Detailed Predictions Table</h4>", unsafe_allow_html=True)
                            
                            display_cols = ["message_text", "Predicted Label"]
                            if has_labels:
                                display_cols = ["message_text", "Actual Label", "Predicted Label"]
                                
                            df_out = df[display_cols].rename(columns={"message_text": "Message Excerpt"})
                            st.dataframe(df_out, use_container_width=True, height=350)
                            
                            # Export CSV
                            csv_buf = io.StringIO()
                            df_out.to_csv(csv_buf, index=False)
                            st.download_button(
                                label="⬇️ Download Predictions as CSV",
                                data=csv_buf.getvalue(),
                                file_name=f"scamshield_batch_results_{datetime.now().strftime('%Y%m%d_%H%M')}.csv",
                                mime="text/csv",
                                use_container_width=True
                            )
            except Exception as e:
                st.error(f"Error parsing CSV file: {e}")

# ─────────────────────────────────────────────────────────────────────────────
# 12. VIEW: THREAT REPORTS
# ─────────────────────────────────────────────────────────────────────────────
elif current_page == "Threat Reports":
    
    st.markdown(
        """
        <div class="pg-card">
            <div class="pg-card-header">
                <div style="font-size:1.8rem;">🛡️</div>
                <div>
                    <h3 class="pg-card-title">Cybersecurity Threat Intelligence Report</h3>
                    <div class="pg-card-subtitle">Generate, audit, and export formal incident documentation</div>
                </div>
            </div>
            <p style="color:#94a3b8; font-size:0.9rem;">
                Formal threat documentation for cybersecurity teams, incident responders, and compliance reporting.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    
    scan = st.session_state["latest_scan"]
    
    if scan is None:
        st.markdown(
            """
            <div class="pg-card" style="text-align:center; padding:3rem 1.5rem;">
                <div style="font-size:3rem; margin-bottom:12px;">📭</div>
                <h4 style="color:#ffffff;">No Scanned Message Available</h4>
                <p style="color:#94a3b8; font-size:0.92rem; max-width:480px; margin:0 auto 1.5rem;">
                    Perform an analysis in the <strong>Email Scanner</strong> to automatically generate a formal incident threat report.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Go to Email Scanner", type="primary"):
            st.session_state["active_nav"] = "Email Scanner"
            st.rerun()
    else:
        # Threat Report Container
        rep_id = scan["id"]
        ts = scan["timestamp"]
        verdict = scan["ml_verdict"]
        score = scan["trustlens_score"]
        tier = scan["trustlens_tier"]
        tier_color = "#ef4444" if tier == "HIGH RISK" else ("#f59e0b" if tier == "MEDIUM RISK" else "#10b981")
        
        st.markdown(
            f"""
            <div class="pg-card" style="border: 1px solid var(--border-bright);">
                <div style="display:flex; justify-content:space-between; align-items:center; border-bottom:1px solid rgba(255,255,255,0.08); padding-bottom:1rem; margin-bottom:1.5rem;">
                    <div>
                        <span style="font-family:'JetBrains Mono'; font-size:0.8rem; color:#00f0ff;">INCIDENT REPORT: {rep_id}</span>
                        <h2 style="color:#ffffff; margin:4px 0 0; font-size:1.6rem;">ScamShield AI Incident Dossier</h2>
                    </div>
                    <div style="text-align:right;">
                        <span style="color:#94a3b8; font-size:0.8rem;">TIMESTAMP (UTC)</span>
                        <div style="font-family:'JetBrains Mono'; font-size:0.85rem; color:#ffffff;">{ts}</div>
                    </div>
                </div>

                <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(220px, 1fr)); gap:1rem; margin-bottom:1.8rem;">
                    <div class="metric-container">
                        <div class="metric-caption">Machine Learning Verdict</div>
                        <div style="font-size:1.3rem; font-weight:800; color:{'#ef4444' if verdict=='Phishing' else '#10b981'}; margin-top:4px;">
                            {verdict.upper()}
                        </div>
                    </div>
                    <div class="metric-container">
                        <div class="metric-caption">TrustLens Suspicion Score</div>
                        <div style="font-size:1.3rem; font-weight:800; color:{tier_color}; margin-top:4px;">
                            {score} / 100 ({tier})
                        </div>
                    </div>
                    <div class="metric-container">
                        <div class="metric-caption">Engine Version</div>
                        <div style="font-size:1.1rem; font-weight:700; color:#38bdf8; margin-top:4px;">
                            ScamShield AI (MNB+Rules)
                        </div>
                    </div>
                </div>

                <h4 style="color:#ffffff; margin-bottom:8px;">Target Communication Excerpt:</h4>
                <div style="background:#081120; border:1px solid rgba(59,130,246,0.2); padding:1rem; border-radius:8px; font-family:'JetBrains Mono'; font-size:0.85rem; color:#cbd5e1; margin-bottom:1.5rem; white-space:pre-wrap;">
{scan['message']}
                </div>

                <h4 style="color:#ffffff; margin-bottom:8px;">Tactics & Threat Indicators Identified:</h4>
            """,
            unsafe_allow_html=True,
        )

        if not scan["findings"]:
            st.markdown("<p style='color:#94a3b8;'>No explicit social engineering indicators detected.</p>", unsafe_allow_html=True)
        else:
            for f in scan["findings"]:
                st.markdown(
                    f"""
                    <div style="background:rgba(16,29,54,0.6); border-left:3px solid {'#ef4444' if f['severity']=='high' else '#f59e0b'}; padding:8px 12px; margin-bottom:8px; border-radius:4px;">
                        <strong style="color:#ffffff;">{f['category']} — {f['label']}</strong>
                        <p style="color:#94a3b8; font-size:0.85rem; margin:2px 0 0;">{f['detail']}</p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

        st.markdown(
            """
                <h4 style="color:#ffffff; margin:1.5rem 0 8px;">Recommended Defensive Playbook:</h4>
                <ol style="color:#cbd5e1; font-size:0.9rem; line-height:1.6; padding-left:1.4rem;">
                    <li><strong>Quarantine Message:</strong> Isolate the communication and ensure no recipient clicks embedded links.</li>
                    <li><strong>Out-of-Band Verification:</strong> If this claims to be from a known service or banking partner, contact them via certified phone numbers.</li>
                    <li><strong>Block Sender Domain & IP:</strong> Add suspicious hostnames to email gateway and firewall blocklists.</li>
                    <li><strong>Audit Host Endpoint:</strong> If the message was clicked by an employee, trigger endpoint antivirus scans immediately.</li>
                </ol>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Download Buttons
        st.markdown("<br>", unsafe_allow_html=True)
        rep_col1, rep_col2 = st.columns(2)
        
        # Build Text Report
        text_report = f"""================================================================================
SCAMSHIELD AI — CYBERSECURITY THREAT INTELLIGENCE REPORT
Report ID: {rep_id}
Generated: {ts}
================================================================================

1. EXECUTIVE SUMMARY
-------------------
ML Classification Verdict : {verdict}
TrustLens Suspicion Score : {score} / 100 ({tier})
Engine Pipeline           : TF-IDF Vectorizer + Multinomial Naive Bayes
Analysis Mode             : Explainable Multi-Vector Behavioral Assessment

2. ANALYZED COMMUNICATION
-------------------------
{scan['message']}

3. DETECTED THREAT INDICATORS
-----------------------------
"""
        if scan["findings"]:
            for i, f in enumerate(scan["findings"], 1):
                text_report += f"\n[{i}] Category : {f['category']}\n    Severity : {f['severity'].upper()}\n    Detail   : {f['detail']}\n    Guidance : {f['recommendation']}\n"
        else:
            text_report += "No behavioral red flags matched.\n"

        text_report += f"""
4. PRESCRIBED MITIGATION PROTOCOL
---------------------------------
[1] Quarantine the message and do not interact with links or attachments.
[2] Verify sender authenticity through official out-of-band channels.
[3] Report incident to corporate IT Security or official bodies (CISA/FTC).

================================================================================
DISCLAIMER: ScamShield AI provides automated heuristic and machine learning
threat analysis. This report is informational and should be paired with human
investigation.
================================================================================
"""
        with rep_col1:
            st.download_button(
                label="📥 Download Full Security Report (.txt)",
                data=text_report,
                file_name=f"ScamShield_Report_{rep_id}.txt",
                mime="text/plain",
                use_container_width=True
            )
            
        # Build CSV Summary
        csv_row = [{
            "Report_ID": rep_id,
            "Timestamp": ts,
            "ML_Verdict": verdict,
            "TrustLens_Score": score,
            "Risk_Tier": tier,
            "Flags_Count": len(scan["findings"]),
            "Message_Sample": scan["message"][:120]
        }]
        import pandas as pd
        df_rep = pd.DataFrame(csv_row)
        csv_rep_buf = io.StringIO()
        df_rep.to_csv(csv_rep_buf, index=False)
        
        with rep_col2:
            st.download_button(
                label="📊 Download Incident Metadata (.csv)",
                data=csv_rep_buf.getvalue(),
                file_name=f"ScamShield_Incident_{rep_id}.csv",
                mime="text/csv",
                use_container_width=True
            )

# ─────────────────────────────────────────────────────────────────────────────
# 13. VIEW: PHISHING AWARENESS & EDUCATION
# ─────────────────────────────────────────────────────────────────────────────
elif current_page == "Phishing Awareness":
    
    st.markdown(
        """
        <div class="pg-card">
            <div class="pg-card-header">
                <div style="font-size:1.8rem;">🎓</div>
                <div>
                    <h3 class="pg-card-title">Phishing Awareness & Training Centre</h3>
                    <div class="pg-card-subtitle">Interactive threat recognition simulator and official cybersecurity guidelines</div>
                </div>
            </div>
            <p style="color:#94a3b8; font-size:0.9rem;">
                Test your security reflexes with real-world scenarios, learn how social engineering attacks operate, 
                and master CISA-recommended personal defense protocols.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    
    subtab1, subtab2 = st.tabs(["🎯 Interactive Phishing Simulator", "📚 Educational Security Centre"])
    
    # ── SUBTAB 1: SIMULATOR ──
    with subtab1:
        st.markdown(
            """
            <div style="margin-bottom:1.2rem;">
                <h4 style="color:#ffffff; margin:0 0 4px;">Scenario Challenge Lab</h4>
                <p style="color:#94a3b8; font-size:0.88rem;">
                    Analyze each sample communication below and decide whether it is <strong>Legitimate</strong> or <strong>Phishing</strong>.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        
        # Scenarios Database
        scenarios = [
            {
                "id": 1,
                "title": "Scenario 1: Critical Payroll Direct Deposit Notice",
                "sender": "Payroll Support <hr-alerts@secure-payroll-portal-update.com>",
                "subject": "ACTION REQUIRED: Direct Deposit Failure - Update Banking Today",
                "body": "Dear Employee,\n\nWe were unable to process your scheduled salary deposit due to an outdated routing number. To avoid salary payment delays, please log in immediately within 12 hours and verify your bank account details.\n\nVerify Details: http://secure-payroll-portal-update.com/login\n\nThank you,\nPayroll Services Department",
                "is_phish": True,
                "red_flags": [
                    "Urgency coercion ('within 12 hours')",
                    "Demands sensitive banking credentials",
                    "Lookalike domain ('secure-payroll-portal-update.com')",
                    "Insecure HTTP link in payment portal"
                ],
                "explanation": "Attackers frequently impersonate HR or Payroll departments with artificial deadlines to trick employees into surrendering bank login details."
            },
            {
                "id": 2,
                "title": "Scenario 2: Google Calendar Collaboration Invite",
                "sender": "Google Calendar <calendar-notification@google.com>",
                "subject": "Invitation: Quarterly Architecture Review @ Thu Nov 12, 2026",
                "body": "Hi Kavya,\n\nAlex Chen has invited you to the following event:\nQuarterly Architecture Review\nWhen: Thursday, Nov 12, 2026 · 2:00 PM – 3:00 PM (IST)\nWhere: Google Meet (meet.google.com/abc-defg-hij)\n\nView your calendar at https://calendar.google.com",
                "is_phish": False,
                "red_flags": [],
                "explanation": "Legitimate automated notification from a genuine Google domain (google.com) with official HTTPS Google Meet endpoints and no coercive demands."
            },
            {
                "id": 3,
                "title": "Scenario 3: Courier Delivery Rescheduling Fee",
                "sender": "Express Delivery <sms-notice@speedpost-delivery-fee.net>",
                "subject": "Package #83921 On Hold",
                "body": "Your package cannot be delivered due to an unpaid $1.50 customs fee. Click here to confirm payment details or package will be returned to sender: http://bit.ly/pay-customs-now",
                "is_phish": True,
                "red_flags": [
                    "Masked destination (bit.ly link)",
                    "Threat of returning package",
                    "Unsolicited fee request via SMS/email",
                    "Non-official postal domain"
                ],
                "explanation": "Postal smishing lures trick victims into providing credit card numbers on cloned fake courier websites."
            },
            {
                "id": 4,
                "title": "Scenario 4: IT Desk Routine Maintenance Notice",
                "sender": "IT Infrastructure Team <it-support@college.edu>",
                "subject": "Scheduled Weekend Maintenance: Campus Wi-Fi & LMS",
                "body": "Hello Everyone,\n\nPlease note that campus servers will undergo routine maintenance this Saturday between 1:00 AM and 3:00 AM. Access to the portal may experience brief interruptions. No action is required from students or faculty.\n\nIT Services Team",
                "is_phish": False,
                "red_flags": [],
                "explanation": "Standard informational memo from an official institutional domain. It explicitly states 'No action is required' and requests zero credentials."
            }
        ]
        
        sim_col1, sim_col2 = st.columns([1, 1])
        
        for idx, sc in enumerate(scenarios):
            col_target = sim_col1 if idx % 2 == 0 else sim_col2
            with col_target:
                st.markdown(
                    f"""
                    <div class="pg-card" style="margin-bottom:1.2rem;">
                        <h4 style="color:#ffffff; margin:0 0 6px;">{sc['title']}</h4>
                        <div style="font-size:0.8rem; color:#94a3b8; margin-bottom:8px;">
                            <strong>From:</strong> <code>{sc['sender']}</code><br>
                            <strong>Subject:</strong> {sc['subject']}
                        </div>
                        <div style="background:#081120; border:1px solid rgba(59,130,246,0.15); padding:10px; border-radius:6px; font-family:'JetBrains Mono'; font-size:0.8rem; color:#cbd5e1; margin-bottom:12px; white-space:pre-wrap;">
{sc['body']}
                        </div>
                    """,
                    unsafe_allow_html=True,
                )
                
                ans = st.radio(
                    f"Verdict for {sc['title']}:",
                    options=["Select choice...", "Legitimate Message", "Phishing Threat"],
                    key=f"sim_ans_{sc['id']}"
                )
                
                if ans != "Select choice...":
                    user_is_phish = (ans == "Phishing Threat")
                    is_correct = (user_is_phish == sc["is_phish"])
                    
                    if is_correct:
                        st.markdown(
                            f"""
                            <div style="background:rgba(16,185,129,0.12); border-left:3px solid #10b981; padding:8px 12px; border-radius:4px; font-size:0.85rem; color:#6ee7b7;">
                                <strong>✅ Correct!</strong> {sc['explanation']}
                            </div>
                            """,
                            unsafe_allow_html=True,
                        )
                    else:
                        st.markdown(
                            f"""
                            <div style="background:rgba(239,68,68,0.12); border-left:3px solid #ef4444; padding:8px 12px; border-radius:4px; font-size:0.85rem; color:#fca5a5;">
                                <strong>❌ Incorrect.</strong> This was a <strong>{'Phishing Threat' if sc['is_phish'] else 'Legitimate Message'}</strong>.<br>
                                {sc['explanation']}
                            </div>
                            """,
                            unsafe_allow_html=True,
                        )
                    
                    if sc["red_flags"]:
                        st.markdown("<p style='font-size:0.8rem; color:#f59e0b; margin:6px 0 2px;'><strong>Red Flags Present:</strong></p>", unsafe_allow_html=True)
                        for rf in sc["red_flags"]:
                            st.markdown(f"<span style='font-size:0.78rem; color:#cbd5e1;'>• {rf}</span><br>", unsafe_allow_html=True)
                
                st.markdown("</div>", unsafe_allow_html=True)

    # ── SUBTAB 2: EDUCATIONAL CENTRE ──
    with subtab2:
        st.markdown(
            """
            <div class="pg-card">
                <h3 style="color:#ffffff; margin:0 0 1rem;">Official Cybersecurity Educational Guide</h3>
                <p style="color:#94a3b8; font-size:0.92rem; line-height:1.6;">
                    Phishing remains the primary vector for credential theft, ransomware deployment, and enterprise intrusion. 
                    Adopting defensive hygiene minimizes human risk.
                </p>
                <hr style="border-color:rgba(255,255,255,0.06); margin:1.2rem 0;">
                
                <h4 style="color:#00f0ff; margin-bottom:8px;">1. What is Phishing?</h4>
                <p style="font-size:0.9rem; color:#cbd5e1; line-height:1.6;">
                    Phishing is a social engineering attack where malicious actors impersonate trusted organizations, colleagues, 
                    or authority figures to manipulate individuals into disclosing sensitive data, clicking malware droppers, 
                    or executing unauthorized financial transfers.
                </p>

                <h4 style="color:#00f0ff; margin:1.2rem 0 8px;">2. Prominent Phishing Attack Vectors</h4>
                <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(260px, 1fr)); gap:1rem; margin-bottom:1rem;">
                    <div style="background:rgba(11,21,40,0.8); padding:1rem; border-radius:8px; border:1px solid rgba(59,130,246,0.15);">
                        <strong style="color:#ffffff;">Spear Phishing</strong>
                        <p style="font-size:0.85rem; color:#94a3b8; margin:4px 0 0;">Highly customized attacks targeting specific employees or students using researched personal context.</p>
                    </div>
                    <div style="background:rgba(11,21,40,0.8); padding:1rem; border-radius:8px; border:1px solid rgba(59,130,246,0.15);">
                        <strong style="color:#ffffff;">Smishing (SMS Phishing)</strong>
                        <p style="font-size:0.85rem; color:#94a3b8; margin:4px 0 0;">Fraudulent text messages regarding parcel delivery, bank freezes, or OTP verification links.</p>
                    </div>
                    <div style="background:rgba(11,21,40,0.8); padding:1rem; border-radius:8px; border:1px solid rgba(59,130,246,0.15);">
                        <strong style="color:#ffffff;">Business Email Compromise (BEC)</strong>
                        <p style="font-size:0.85rem; color:#94a3b8; margin:4px 0 0;">Attackers impersonate executives, professors, or vendors requesting urgent invoice settlements or gift cards.</p>
                    </div>
                    <div style="background:rgba(11,21,40,0.8); padding:1rem; border-radius:8px; border:1px solid rgba(59,130,246,0.15);">
                        <strong style="color:#ffffff;">Clone Phishing</strong>
                        <p style="font-size:0.85rem; color:#94a3b8; margin:4px 0 0;">An authentic past email is duplicated, but its attachment or destination link is swapped with an exploit.</p>
                    </div>
                </div>

                <h4 style="color:#00f0ff; margin:1.2rem 0 8px;">3. Universal Phishing Warning Signs</h4>
                <ul style="font-size:0.9rem; color:#cbd5e1; line-height:1.7;">
                    <li><strong>Artificial Urgency:</strong> Demands to act within minutes or hours under threat of penalties or account closure.</li>
                    <li><strong>Mismatched Sender Domains:</strong> Display name claims to be "PayPal Support", but sender email is <code>service@xzy-982.net</code>.</li>
                    <li><strong>Generic Salutations:</strong> "Dear Customer" or "Dear Account Holder" instead of personalized greetings.</li>
                    <li><strong>Unsolicited Attachments:</strong> File extensions such as <code>.exe</code>, <code>.scr</code>, <code>.zip</code>, or macro-enabled documents.</li>
                </ul>

                <h4 style="color:#00f0ff; margin:1.2rem 0 8px;">4. What To Do If You Clicked a Suspicious Link</h4>
                <ol style="font-size:0.9rem; color:#cbd5e1; line-height:1.7;">
                    <li><strong>Disconnect Network:</strong> Unplug Ethernet or disconnect Wi-Fi to stop active data exfiltration or malware downloads.</li>
                    <li><strong>Change Credentials Immediately:</strong> From a separate, clean device, change passwords for affected services.</li>
                    <li><strong>Enable Multi-Factor Authentication (MFA):</strong> Ensure unauthorized logins cannot succeed with stolen passwords alone.</li>
                    <li><strong>Notify IT / Financial Institutions:</strong> Alert your college IT desk or freeze credit cards immediately.</li>
                </ol>

                <h4 style="color:#00f0ff; margin:1.2rem 0 8px;">5. Official Phishing Reporting Authorities</h4>
                <p style="font-size:0.9rem; color:#cbd5e1;">
                    Report confirmed cyber threats to national cybersecurity response organizations:
                </p>
                <div style="display:flex; gap:1rem; flex-wrap:wrap; margin-top:8px;">
                    <a href="https://www.cisa.gov/report" target="_blank" style="background:#1e3a8a; color:#ffffff; padding:6px 14px; border-radius:6px; text-decoration:none; font-size:0.85rem; font-weight:600;">
                        🔗 CISA Incident Reporting (CISA.gov)
                    </a>
                    <a href="https://reportfraud.ftc.gov" target="_blank" style="background:#0f766e; color:#ffffff; padding:6px 14px; border-radius:6px; text-decoration:none; font-size:0.85rem; font-weight:600;">
                        🔗 FTC Fraud Reporting (FTC.gov)
                    </a>
                    <a href="https://apwg.org" target="_blank" style="background:#475569; color:#ffffff; padding:6px 14px; border-radius:6px; text-decoration:none; font-size:0.85rem; font-weight:600;">
                        🔗 Anti-Phishing Working Group (APWG)
                    </a>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

# ─────────────────────────────────────────────────────────────────────────────
# 14. FOOTER & COMPLIANCE DISCLOSURE
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("<br><hr style='border-color:rgba(255,255,255,0.06);'><br>", unsafe_allow_html=True)
st.markdown(
    """
    <div style="text-align:center; padding:1.5rem 0; color:#64748b; font-size:0.82rem; line-height:1.6;">
        <p style="margin:0 0 6px;">
            <strong>ScamShield AI: TrustLens</strong> — Smart Phishing Email and Message Detection System
        </p>
        <p style="margin:0 0 8px;">
            Designed for third-semester AI-ML research & demonstration. All analysis runs locally on your machine without external data transmission.
        </p>
        <p style="margin:0;">
            Educational guidance follows <a href="https://www.cisa.gov/secure-our-world" target="_blank" style="color:#38bdf8; text-decoration:none;">CISA "Secure Our World"</a> standards.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)
