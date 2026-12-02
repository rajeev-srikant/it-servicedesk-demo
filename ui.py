"""Look and feel helpers (Microsoft 365 / Teams style): icons, the welcome illustration and the Fluent style sheet.

Only changes how the screen looks. Nothing here changes what the agent does.
Icons are Google "Material Symbols" (already bundled with Streamlit, no download needed).
"""

def icon(name, cls=""):
    """An icon inside our own HTML, e.g. icon("support_agent")."""
    return f'<span class="mi {cls}">{name}</span>'


# Icons for the admin menu
NAV_ICONS = {"Dashboard": "dashboard", "Business value": "trending_up", "Tickets": "confirmation_number",
             "Incidents": "crisis_alert", "SharePoint": "share", "Knowledge base": "menu_book",
             "Live chats": "forum", "Assistant": "smart_toy", "Chats": "history", "Audit log": "fact_check",
             "Quality & cost": "insights"}

# Icons for the suggested questions, chosen by keywords (English and Japanese)
_TOPIC_ICONS = [
    (("password", "パスワード"), "key"),
    (("vpn",), "vpn_lock"),
    (("outlook", "email", "メール"), "mail"),
    (("acrobat", "adobe", "pdf"), "picture_as_pdf"),
    (("print", "印刷", "プリンタ"), "print"),
    (("keyboard", "キーボード"), "keyboard"),
    (("wi-fi", "wifi", "wi‑fi"), "wifi"),
    (("monitor", "モニター"), "desktop_windows"),
    (("laptop", "ノートpc", "pc"), "laptop_windows"),
    (("teams",), "groups"),
    (("mfa", "authenticator", "認証"), "phonelink_lock"),
    (("locked", "ロック"), "lock"),
    (("usb", "policy", "ポリシー", "規程"), "policy"),
    (("history", "履歴"), "history"),
    (("status", "状況", "open", "未完了"), "confirmation_number"),
    (("move", "移して"), "move_item"),
    (("tickets", "チケット"), "confirmation_number"),
]


_KPI_ICONS = [("open", "inbox"), ("new", "add_circle"), ("resolved", "task_alt"), ("response", "reply"),
              ("resolution", "verified"), ("median", "timer"), ("self-help", "lightbulb"), ("via the agent", "smart_toy"),
              ("time saved", "savings")]


def kpi_icon(label):
    t = label.lower()
    return next((name for word, name in _KPI_ICONS if word in t), "monitoring")


def topic_icon(text):
    t = text.lower()
    for words, name in _TOPIC_ICONS:
        if any(w in t for w in words):
            return f":material/{name}:"
    return ":material/chat_bubble:"


# Small illustration for the welcome card (drawn here, no image files needed)
WELCOME_ART = """
<svg viewBox="0 0 220 150" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="IT virtual agent">
  <circle cx="118" cy="78" r="66" fill="#EBF3FC"/>
  <circle cx="186" cy="26" r="10" fill="#CFE4FA"/>
  <circle cx="34" cy="118" r="7" fill="#CFE4FA"/>
  <rect x="52" y="30" width="124" height="92" rx="10" fill="#FFFFFF" stroke="#D1D1D1"/>
  <rect x="52" y="30" width="124" height="20" rx="10" fill="#0F6CBD"/>
  <rect x="52" y="40" width="124" height="10" fill="#0F6CBD"/>
  <circle cx="64" cy="40" r="3" fill="#FFFFFF" opacity=".85"/><circle cx="74" cy="40" r="3" fill="#FFFFFF" opacity=".6"/>
  <rect x="64" y="60" width="66" height="16" rx="8" fill="#F0F0F0"/>
  <rect x="71" y="66" width="44" height="4" rx="2" fill="#BDBDBD"/>
  <rect x="98" y="84" width="66" height="16" rx="8" fill="#0F6CBD"/>
  <rect x="106" y="90" width="44" height="4" rx="2" fill="#FFFFFF" opacity=".9"/>
  <rect x="64" y="106" width="40" height="8" rx="4" fill="#F0F0F0"/>
  <circle cx="40" cy="62" r="22" fill="#0F6CBD"/>
  <path d="M30 63a10 10 0 0 1 20 0" fill="none" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round"/>
  <rect x="27" y="61" width="6" height="9" rx="3" fill="#FFFFFF"/>
  <rect x="47" y="61" width="6" height="9" rx="3" fill="#FFFFFF"/>
  <path d="M50 70q0 6-8 6" fill="none" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round"/>
  <circle cx="176" cy="114" r="15" fill="#107C10"/>
  <path d="M169 114l5 5 9-10" fill="none" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M196 64l3 7 7 3-7 3-3 7-3-7-7-3 7-3z" fill="#FFB900"/>
  <path d="M24 26l2 5 5 2-5 2-2 5-2-5-5-2 5-2z" fill="#479EF5"/>
</svg>
"""
WELCOME_ART = " ".join(line.strip() for line in WELCOME_ART.splitlines() if line.strip())   # one line: safe in Markdown

# Fluent (Microsoft 365) layer: loaded after the base style sheet, so it wins
FLUENT_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700&display=swap');
:root { --navy:#0F6CBD; --navy-d:#115EA3; --navy-l:#EBF3FC; --bg:#F5F5F5; --line:#E0E0E0; --line2:#F0F0F0;
  --ink:#242424; --ink2:#616161; --ink3:#8A8A8A; --ok:#107C10; --bad:#C50F1F; --warn:#BC4B09; --purple:#5B5FC7;
  --sh2: 0 1px 2px rgba(0,0,0,.14), 0 0 2px rgba(0,0,0,.12);
  --sh4: 0 2px 4px rgba(0,0,0,.14), 0 0 2px rgba(0,0,0,.12);
  --sh8: 0 4px 8px rgba(0,0,0,.14), 0 0 2px rgba(0,0,0,.12); }
html, body, [class*="css"], .stMarkdown, button, input, textarea, select, .stApp {
  font-family: 'Segoe UI Variable Text', 'Segoe UI', -apple-system, BlinkMacSystemFont, 'Noto Sans JP', 'Meiryo', sans-serif !important; }
.mi, [data-testid="stIconMaterial"] { font-family: 'Material Symbols Rounded' !important; font-weight:normal; font-style:normal;
  line-height:1; letter-spacing:normal; text-transform:none; white-space:nowrap; direction:ltr;
  -webkit-font-smoothing:antialiased; font-feature-settings:'liga'; }
.mi { font-size:20px; vertical-align:middle; }
.stApp { background: var(--bg); }

/* buttons: Fluent radius and colours */
button, [data-testid="stBaseButton-secondary"], [data-testid="stBaseButton-primary"] { border-radius:6px !important; }
[data-testid="stBaseButton-secondary"] { border-color:#D1D1D1 !important; background:#fff !important; color:var(--ink) !important; }
[data-testid="stBaseButton-secondary"]:hover { background:#F5F5F5 !important; border-color:#C7C7C7 !important; }
[data-testid="stBaseButton-primary"] { background:var(--navy) !important; border-color:var(--navy) !important; color:#fff !important; }
[data-testid="stBaseButton-primary"]:hover { background:var(--navy-d) !important; }
[data-baseweb="select"] > div, [data-baseweb="input"], [data-testid="stTextArea"] textarea { border-radius:6px !important; }
[data-testid="stExpander"] details { border-radius:8px; border-color:var(--line); background:#fff; }

/* top bar: like the Microsoft 365 app header */
.st-key-tbhead { background:#fff; border:none; border-top:none; border-radius:10px; box-shadow:var(--sh4);
  padding:10px 18px; margin-bottom:16px; }
.tb-logo { width:36px; height:36px; border-radius:8px; background:linear-gradient(135deg,#2B88D8 0%,#0F6CBD 55%,#0C3B72 100%);
  color:#fff; box-shadow:var(--sh2); }
.tb-logo .mi { font-size:22px; color:#fff; }
.tb-title { font-size:16px; font-weight:600; }
.tb-title span { font-weight:400; color:var(--ink2); border-left-color:#D1D1D1; }
.tb-env { color:#616161; background:#F5F5F5; border:1px solid #E0E0E0; border-radius:12px; padding:3px 10px; font-size:12px; }
.tb-env .mi { font-size:15px; margin-right:4px; color:#8A8A8A; vertical-align:-3px; }
.tb-avatar { background:var(--navy); color:#fff; position:relative; font-weight:600; }
.tb-avatar::after { content:""; position:absolute; right:-1px; bottom:-1px; width:10px; height:10px; border-radius:50%;
  background:#6BB700; border:2px solid #fff; }
.st-key-bell [data-testid="stBaseButton-primary"] { background:var(--navy) !important; }

/* admin menu: Teams-style tabs with icons */
.st-key-adminnav { border-bottom:1px solid var(--line); margin:-4px 0 18px 0; }
.st-key-adminnav button { font-size:14px !important; padding:8px 12px !important; border-bottom-width:3px !important;
  border-radius:0 !important; }
.st-key-adminnav button[aria-checked="true"] { color:var(--navy) !important; border-bottom-color:var(--navy) !important; }
.st-key-adminnav button [data-testid="stIconMaterial"] { font-size:18px; margin-right:2px; }

/* cards */
.card, [class*="st-key-tk"], [class*="st-key-apr_"], [class*="st-key-card_"], [class*="st-key-kbd_"],
[class*="st-key-outage_"], [class*="st-key-inc_"], [class*="st-key-gap_"], .kpis, .kpis6, .mail, .hw-rule, .live-bar {
  border-radius:10px !important; border-color:transparent !important; box-shadow:var(--sh2); }
[class*="st-key-tk"], [class*="st-key-apr_"], [class*="st-key-kbd_"], [class*="st-key-outage_"], [class*="st-key-inc_"],
[class*="st-key-gap_"], [class*="st-key-lq_"]:not([class*="st-key-lq_btn"]) { border-left-width:4px !important; border-left-style:solid !important; }
[class*="st-key-tk"] { border-left-color:var(--navy) !important; }
[class*="st-key-apr_"] { border-left-color:var(--purple) !important; }
[class*="st-key-outage_"], [class*="st-key-inc_"] { border-left-color:var(--bad) !important; }
[class*="st-key-gap_"] { border-left-color:var(--warn) !important; }
[class*="st-key-kbd_"] { border-left-color:var(--purple) !important; }
.section-title { color:var(--ink2); font-size:12px; letter-spacing:.5px; display:flex; align-items:center; gap:6px; }
.badge, .sla { border-radius:10px !important; padding:1px 9px !important; }

/* welcome card with illustration */
.welcome { display:flex; gap:18px; align-items:center; padding:22px 24px !important;
  background:linear-gradient(135deg,#FFFFFF 0%,#FFFFFF 55%,#F2F8FE 100%) !important; }
.welcome .w-text { flex:1; min-width:0; }
.welcome .w-art { width:200px; flex-shrink:0; }
.welcome .w-art svg { width:100%; height:auto; display:block; }
.welcome h3 { font-size:21px !important; font-weight:600 !important; }
.caps { border-top:none !important; padding-top:4px !important; gap:8px !important; }
.cap { display:inline-flex; align-items:center; gap:5px; background:#F5F5F5; border-radius:14px; padding:4px 10px 4px 8px;
  font-size:12.5px; color:var(--ink) !important; }
.cap::before { display:none !important; }
.cap .mi { font-size:16px; color:var(--navy); }
@media (max-width: 1100px) { .welcome .w-art { display:none; } }

/* suggested questions: tiles with icons */
.st-key-chips button { border-radius:8px !important; border:1px solid transparent !important; background:#fff !important;
  box-shadow:var(--sh2); min-height:46px; justify-content:flex-start !important; padding-left:14px !important; }
.st-key-chips button:hover { box-shadow:var(--sh8); border-color:transparent !important; color:var(--navy) !important; }
.st-key-chips button [data-testid="stIconMaterial"] { color:var(--navy); font-size:20px; margin-right:6px; }
.st-key-chips button p { text-align:left; }

/* chat */
[data-testid="stChatMessage"] { border-radius:10px !important; border-color:transparent !important; box-shadow:var(--sh2); }
[class*="st-key-msg_user"] [data-testid="stChatMessage"] { background:#E8EBFA !important; box-shadow:none; }
[data-testid="stChatMessageAvatarCustom"] { background:var(--navy) !important; color:#fff !important; border-radius:50% !important; }
[class*="st-key-msg_user"] [data-testid="stChatMessageAvatarCustom"] { background:#5B5FC7 !important; }
[data-testid="stChatInput"] { border-radius:10px !important; box-shadow:var(--sh4); border-color:transparent !important; background:#fff !important; }
[data-testid="stChatInput"] textarea { background:#fff !important; }
.src { border-radius:10px !important; background:#EBF3FC !important; border-color:#CFE4FA !important; color:var(--navy) !important; }
.src::before { content:"📄 " !important; }
.st-key-approval { border-radius:10px !important; box-shadow:var(--sh4); }

/* sidebar like the Teams left rail */
[data-testid="stSidebar"] { background:#FAFAFA; border-right:1px solid #E6E6E6; }
.prof { background:#fff; border-radius:10px; box-shadow:var(--sh2); padding:12px !important; border-bottom:none !important; }
.prof .tb-avatar { width:42px; height:42px; font-size:14px; }

/* login */
.login .tb-logo { width:56px; height:56px; border-radius:12px; }
.login .tb-logo .mi { font-size:32px; }
.login h2 { font-size:24px; }

/* header pill, menu, avatar fixes */
.tb-env { white-space:nowrap; display:inline-flex; align-items:center; }
.st-key-adminnav button { padding:8px 7px !important; font-size:13px !important; }
.st-key-adminnav button [data-testid="stIconMaterial"] { font-size:17px !important; }
.st-key-adminnav [data-testid="stButtonGroup"] > div { gap:0 !important; flex-wrap:wrap; }
[data-testid="stChatMessageAvatarCustom"] [data-testid="stIconMaterial"] { color:#fff !important; }
[data-testid="stChatInput"] > div, [data-testid="stChatInput"] [data-baseweb] { background:#fff !important; }

/* page titles and number tiles with icons */
.dash-title { display:flex; align-items:center; gap:10px; font-size:22px !important; color:var(--ink) !important; }
.t-ico { width:34px; height:34px; border-radius:8px; background:var(--navy-l); color:var(--navy);
  display:inline-flex; align-items:center; justify-content:center; font-size:20px !important; flex-shrink:0; }
.k-ico { font-size:16px !important; color:var(--navy); margin-right:5px; vertical-align:-3px; }
.kl { display:flex; align-items:center; }
.tv-kpi { position:relative; }
.k-big { position:absolute; right:16px; top:14px; font-size:26px !important; color:var(--navy);
  background:var(--navy-l); border-radius:8px; padding:6px; }
.k-warn { color:#BC4B09 !important; background:#FFF4CE !important; }
.k-bad { color:#C50F1F !important; background:#FDE7E9 !important; }

/* cards on the team, management and dashboard pages (their own style sheets load later) */
.tv-kpi, .tv-alert, [class*="st-key-tq_"], .bn-card, [class*="st-key-bn_"], .bn-table, .kpis6, [class*="st-key-card_"] {
  border-radius:10px !important; border:1px solid transparent !important; box-shadow:var(--sh2) !important; }
.bn-card.mid { box-shadow:0 0 0 2px var(--navy), var(--sh8) !important; }
.bn-big, .kv { color:var(--ink) !important; }
.tv-alert { border-left:4px solid #BC4B09 !important; }

/* footer */
.foot .mi { font-size:15px; vertical-align:-3px; color:var(--ink3); }

/* ===== Enterprise polish (v40) ===== */
/* dark app bar, like the Microsoft 365 suite header */
.st-key-tbhead { background:linear-gradient(90deg,#0A2E5C 0%,#0F4C8F 60%,#0F6CBD 100%) !important; box-shadow:var(--sh8) !important;
  border-radius:12px !important; padding:10px 20px !important; }
.st-key-tbhead .tb-title { color:#fff !important; font-size:17px; letter-spacing:.2px; }
.st-key-tbhead .tb-title span { color:rgba(255,255,255,.82) !important; border-left-color:rgba(255,255,255,.35) !important; }
.st-key-tbhead .tb-logo { background:#fff !important; box-shadow:none; }
.st-key-tbhead .tb-logo .mi { color:#0F6CBD !important; }
.st-key-tbhead .tb-env { background:rgba(255,255,255,.14) !important; border:1px solid rgba(255,255,255,.25) !important; color:#fff !important; }
.st-key-tbhead .tb-env .mi { color:#fff !important; }
.st-key-tbhead .tb-uname { color:#fff !important; }
.st-key-tbhead .tb-urole { color:rgba(255,255,255,.78) !important; }
.st-key-tbhead .tb-avatar { background:#fff !important; color:#0F4C8F !important; }
.st-key-tbhead .tb-avatar::after { border-color:#0F4C8F !important; }
.st-key-langbox [data-baseweb="select"] > div { background:rgba(255,255,255,.12) !important; border-color:rgba(255,255,255,.35) !important; color:#fff !important; }
.st-key-langbox [data-baseweb="select"] div, .st-key-langbox [data-baseweb="select"] span { color:#fff !important; }
.st-key-langbox [data-baseweb="select"] svg { fill:#fff !important; color:#fff !important; }
.st-key-bell button { background:rgba(255,255,255,.12) !important; border:1px solid rgba(255,255,255,.35) !important; color:#fff !important; }
.st-key-bell button * { color:#fff !important; }
.st-key-bell [data-testid="stBaseButton-primary"] { background:#fff !important; border-color:#fff !important; }
.st-key-bell [data-testid="stBaseButton-primary"] * { color:#0F4C8F !important; font-weight:600; }

/* welcome: blue hero banner */
.welcome { background:linear-gradient(120deg,#0F6CBD 0%,#2B88D8 100%) !important; color:#fff; box-shadow:var(--sh8) !important;
  border-radius:12px !important; }
.welcome h3 { color:#fff !important; font-size:23px !important; }
.welcome p { color:rgba(255,255,255,.92) !important; }
.welcome .cap { background:rgba(255,255,255,.16); color:#fff !important; }
.welcome .cap .mi { color:#fff; }
.welcome .w-art svg circle:first-child { fill:rgba(255,255,255,.18); }

/* calmer, modern section headings */
.section-title { text-transform:none !important; font-size:14px !important; font-weight:600 !important; color:var(--ink) !important;
  letter-spacing:0 !important; margin:10px 0 10px 0 !important; }

/* suggested questions: left aligned */
.st-key-chips button > div { justify-content:flex-start !important; width:100%; }
.st-key-chips button { font-weight:500; }

/* source tags with a document icon */
.src::before { content:"description" !important; font-family:'Material Symbols Rounded' !important; font-size:15px;
  vertical-align:-3px; margin-right:4px; color:var(--navy); }

/* sidebar */
[data-testid="stSidebar"] .side-foot { border-top:1px solid #E6E6E6; padding-top:12px; }
.foot { color:#8A8A8A; }

/* white page background (v41): cards keep a thin border so they still stand out */
:root { --bg:#FFFFFF; }
.stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] { background:#FFFFFF !important; }
.card:not(.welcome), [class*="st-key-tk"], [class*="st-key-apr_"], [class*="st-key-card_"], [class*="st-key-kbd_"],
[class*="st-key-outage_"], [class*="st-key-inc_"], [class*="st-key-gap_"], .kpis, .kpis6, .mail, .hw-rule, .live-bar,
.tv-kpi, .tv-alert, [class*="st-key-tq_"], .bn-card, [class*="st-key-bn_"], .bn-table, .st-key-chips button,
[data-testid="stChatMessage"], [data-testid="stChatInput"], .prof {
  border-top:1px solid #E6E6E6 !important; border-right:1px solid #E6E6E6 !important; border-bottom:1px solid #E6E6E6 !important; }
.card:not(.welcome), .kpis, .kpis6, .mail, .hw-rule, .live-bar, .tv-kpi, [class*="st-key-card_"], [class*="st-key-bn_"],
.bn-table, .bn-card:not(.mid), .st-key-chips button, [data-testid="stChatInput"], .prof { border-left:1px solid #E6E6E6 !important; }
[class*="st-key-msg_user"] [data-testid="stChatMessage"] { border-color:#DADFF7 !important; }
[data-testid="stSidebar"] { background:#FAFAFA !important; }
"""
