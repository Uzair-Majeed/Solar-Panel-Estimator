# pyrefly: ignore [missing-import]
import streamlit as st
import numpy as np
import os
from model_loader import load_model, predict_energy_consumption, calculate_panel_bounds

st.set_page_config(
    page_title="Home Solar Panel Estimator – Pakistan",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

html, body,
[data-testid="stAppViewContainer"],
[data-testid="stAppViewContainer"] > .main {
    font-family: 'Inter', sans-serif !important;
    background-color: #1D2128 !important;
    color: #F4F2F2 !important;
}
[data-testid="stHeader"]  { background: transparent !important; }
[data-testid="stToolbar"] { display: none !important; }
[data-testid="stSidebar"] { display: none !important; }
footer { display: none !important; }
[data-testid="stAppViewContainer"] > .main > .block-container {
    padding-top: 2rem;
    padding-bottom: 4rem;
    max-width: 1400px;
}

/* ── All text on dark bg ── */
label, p, span, div, h1, h2, h3 { color: #F4F2F2; }

/* ── Input card (amber top border) ── */
.input-card {
    background: #23282F;
    border: 1px solid #2E343D;
    border-top: 3px solid #FF9E20;
    border-radius: 12px;
    padding: 24px 24px 20px 24px;
    margin-bottom: 28px;
}

/* ── Slider overrides ── */
[data-testid="stSlider"] [data-testid="stSliderTrack"] > div:first-child {
    background: #3A3F49 !important;
}
[data-testid="stSlider"] [data-testid="stSliderTrack"] > div:nth-child(2) {
    background: #FF9E20 !important;
}
[data-testid="stSlider"] [data-baseweb="slider"] [role="slider"] {
    background: #FF9E20 !important;
    border-color: #FF9E20 !important;
    box-shadow: 0 0 0 4px rgba(255,158,32,.2) !important;
    width: 18px !important; height: 18px !important;
}
[data-testid="stSlider"] p {
    color: #64748b !important;
    font-size: 10px !important;
}

/* ── Number input dark ── */
[data-testid="stNumberInput"] input {
    background-color: #2E343D !important;
    border: 1px solid #3A3F49 !important;
    color: #F4F2F2 !important;
    border-radius: 8px !important;
    font-size: 15px !important;
    font-weight: 600 !important;
    text-align: center !important;
}
[data-testid="stNumberInput"] button {
    background-color: #3A3F49 !important;
    border: 1px solid #4A4F59 !important;
    color: #F4F2F2 !important;
    border-radius: 6px !important;
}
[data-testid="stNumberInput"] button:hover {
    background-color: #FF9E20 !important;
    border-color: #FF9E20 !important;
}
[data-testid="stNumberInput"] button p {
    color: #F4F2F2 !important;
}
[data-testid="stNumberInput"] button svg { stroke: #F4F2F2 !important; fill: #F4F2F2 !important; }

/* ── Text / generic inputs dark ── */
[data-testid="stTextInput"] input,
input[type="text"], input[type="number"] {
    background-color: #2E343D !important;
    border: 1px solid #3A3F49 !important;
    color: #F4F2F2 !important;
    border-radius: 8px !important;
}
[data-baseweb="input"] {
    background-color: #2E343D !important;
    border: 1px solid #3A3F49 !important;
    border-radius: 8px !important;
}
[data-baseweb="input"] input { color: #F4F2F2 !important; }

/* ── Selectbox dark ── */
[data-testid="stSelectbox"] [data-baseweb="select"] > div {
    background-color: #2E343D !important;
    border: 1px solid #3A3F49 !important;
    color: #F4F2F2 !important;
    border-radius: 8px !important;
}
[data-testid="stSelectbox"] span { color: #F4F2F2 !important; }
[data-baseweb="popover"] { background: #2E343D !important; }
[data-baseweb="menu"] { background: #2E343D !important; }
[data-baseweb="menu"] li { color: #F4F2F2 !important; }
[data-baseweb="menu"] li:hover { background: #3A3F49 !important; }

/* ── Toggle ── */
[data-testid="stToggle"] input:checked + div {
    background-color: #FF9E20 !important;
}
[data-testid="stToggle"] > label > div {
    color: #F4F2F2 !important;
}

/* ── CTA button ── */
div.stButton > button {
    background: #FF9E20 !important;
    color: #1D2128 !important;
    font-weight: 700 !important;
    font-size: 15px !important;
    border: none !important;
    border-radius: 40px !important;
    padding: 14px 48px !important;
    box-shadow: 0 4px 20px rgba(255,158,32,.35) !important;
    transition: background .15s !important;
    letter-spacing: .2px !important;
    display: block !important;
    margin: 0 auto !important;
}
div.stButton > button:hover { background: #e8890a !important; }

/* ── Tier cards ── */
.tier-grid { display: flex; gap: 12px; margin-top: 16px; }
.tier-card {
    flex: 1;
    background: #23282F;
    border: 1px solid #2E343D;
    border-radius: 10px;
    padding: 14px;
    position: relative;
}
.tier-card.sel { border: 2px solid #FF9E20; }
.tier-badge {
    font-size: 8px; font-weight: 700;
    color: #94a3b8;
    text-transform: uppercase; letter-spacing: 1px;
    margin-bottom: 8px;
}
.tier-rec {
    position: absolute; top: 12px; right: 12px;
    background: #215E61; color: #fff;
    font-size: 8px; font-weight: 700;
    padding: 3px 8px; border-radius: 20px;
    text-transform: uppercase; letter-spacing: .5px;
}
.tier-tech { font-size: 10px; color: #94a3b8; margin-bottom: 2px; }
.tier-watt { font-size: 11px; color: #64748b; margin-bottom: 10px; }
.tier-price {
    font-size: 20px; font-weight: 800; color: #F4F2F2;
    margin-bottom: 4px; line-height: 1;
}
.tier-price-unit { font-size: 12px; font-weight: 400; color: #94a3b8; }
.tier-desc { font-size: 11px; color: #94a3b8; margin: 10px 0; line-height: 1.4; }
.tier-brands-lbl { font-size: 8px; font-weight: 700; color: #64748b; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 3px; }
.tier-brands-val { font-size: 11px; color: #F4F2F2; font-weight: 600; }

/* ── Results ── */
.results-wrap {
    display: flex; gap: 24px; margin-top: 24px;
    flex-wrap: wrap;
    justify-content: center;
}
.res-left, .res-right {
    flex: 1;
    min-width: 300px;
    max-width: 450px;
    background: #23282F;
    border: 1px solid #2E343D;
    border-radius: 12px;
    padding: 24px;
}
.res-eyebrow {
    font-size: 10px; font-weight: 700; color: #FF9E20;
    text-transform: uppercase; letter-spacing: 1.2px;
    margin-bottom: 12px;
}
.res-label { font-size: 18px; font-weight: 600; color: #F4F2F2; line-height: 1.2; }
.res-number {
    font-size: 42px; font-weight: 800; color: #F4F2F2;
    line-height: 1.1; margin-bottom: 12px;
}
.res-caption { font-size: 11px; color: #64748b; line-height: 1.5; font-style: italic; }
.cost-lbl { font-size: 11px; font-weight: 600; color: #94a3b8; margin-bottom: 6px; }
.cost-range {
    font-size: 22px; font-weight: 800; color: #F4F2F2;
    margin-bottom: 14px; line-height: 1.1;
}
.cost-note-box {
    background: rgba(255,158,32,.12);
    border: 1px solid rgba(255,158,32,.25);
    border-radius: 8px;
    padding: 10px 12px;
    font-size: 10.5px; color: #94a3b8;
    line-height: 1.4; margin-bottom: 16px;
}
.savings-lbl {
    font-size: 11px; font-weight: 700; color: #215E61;
    text-transform: uppercase; letter-spacing: .8px;
    margin-bottom: 4px;
}
.savings-val { font-size: 22px; font-weight: 800; color: #FF9E20; }

/* ── Section headings ── */
.section-head { text-align: center; margin: 32px 0 4px 0; }
.section-head h2 { font-size: 22px; font-weight: 700; color: #F4F2F2; margin: 0; }
.section-head p  { font-size: 13px; color: #64748b; margin: 6px 0 0 0; }

/* ── Misc label helpers ── */
.field-lbl { font-size: 12px; font-weight: 600; color: #94a3b8; margin-bottom: 2px; }
.amber-val { font-size: 13px; font-weight: 700; color: #FF9E20; text-align: right; }

/* ── Divider ── */
hr { border-color: #2E343D !important; }

/* ── Toggle label color fix ── */
[data-testid="stToggle"] label span { color: #F4F2F2 !important; }

/* ── Image container ── */
.image-container {
    display: flex;
    justify-content: center;
    align-items: center;
    padding: 20px;
}
.image-container img {
    max-width: 100%;
    max-height: 50vh; /* Scaled back so results fit cleanly below */
    border-radius: 16px;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
    object-fit: cover;
}

/* ── Hide the left image column entirely on small screens ── */
@media (max-width: 992px) {
    [data-testid="stColumn"]:nth-of-type(1) {
        display: none !important;
    }
}

</style>
""", unsafe_allow_html=True)


# ── Tier card HTML helper ─────────────────────────────────────────────────────
def tier_html(badge, name, tech, watt, price, desc, brands, selected, recommended=False):
    sel = "sel" if selected else ""
    rec = '<div class="tier-rec">✓ RECOMMENDED</div>' if recommended else ""
    return f"""
<div class="tier-card {sel}">
  {rec}
  <div class="tier-badge">{badge}</div>
  <div style="font-size:16px;font-weight:800;color:#F4F2F2;margin-bottom:2px">{name}</div>
  <div class="tier-tech">{tech}</div>
  <div class="tier-watt">{watt}</div>
  <div class="tier-price">PKR {price}<span class="tier-price-unit"> /watt</span></div>
  <p class="tier-desc">{desc}</p>
  <div class="tier-brands-lbl">Brands</div>
  <div class="tier-brands-val">{brands}</div>
</div>"""

# ── Load model ────────────────────────────────────────────────────────────────
try:
    model = load_model()
    model_ready = True
except Exception as e:
    st.error(f"Model error: {e}")
    model_ready = False

if not model_ready:
    st.warning("Ensure `energy_consumption_model.pkl` is in the `App/` folder.")
    st.stop()

if "estimated" not in st.session_state:
    st.session_state.estimated = False

# ══════════════════════════════════════════════════════════════════════════════
#  MAIN LAYOUT
# ══════════════════════════════════════════════════════════════════════════════

# The array [1.2, 1.0] sets the width ratio between the left (image) and right (calc).
img_col, main_col = st.columns([1.2, 1.0], gap="large")

with img_col:
    # Use HTML to display the image with CSS styling
    img_path = os.path.join(os.path.dirname(__file__), '..', 'assets', 'solar_art.jpeg')
    st.image(img_path, use_container_width=True)

with main_col:
    # ══════════════════════════════════════════════════════════════════════════════
    #  HEADER
    # ══════════════════════════════════════════════════════════════════════════════
    st.markdown("""
    <div style="text-align:center;padding:12px 0 24px 0">
      <h1 style="font-size:32px;font-weight:800;color:#F4F2F2;letter-spacing:-0.5px;margin:0 0 8px 0">
        Home Solar Panel Estimator
      </h1>
      <p style="font-size:14px;color:#64748b;margin:0;line-height:1.5">
        Estimate how many solar panels your home needs and what it'll cost<br>in PKR.
      </p>
    </div>
    """, unsafe_allow_html=True)

    # ══════════════════════════════════════════════════════════════════════════════
    #  INPUT CARD
    # ══════════════════════════════════════════════════════════════════════════════
    st.markdown('<div class="input-card">', unsafe_allow_html=True)

    left, right = st.columns(2, gap="large")

    with left:
        # Temperature
        tl, tr = st.columns([7, 3])
        with tl: st.markdown('<div class="field-lbl">Average Temperature (°C)</div>', unsafe_allow_html=True)
        with tr: temp_ph = st.empty()
        temp = st.slider("temp_s", 0, 45, 32, 1, label_visibility="collapsed")
        temp_ph.markdown(f'<div class="amber-val">{temp}°C</div>', unsafe_allow_html=True)

        st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)

        # Humidity
        hl, hr = st.columns([7, 3])
        with hl: st.markdown('<div class="field-lbl">Average Humidity (%)</div>', unsafe_allow_html=True)
        with hr: hum_ph = st.empty()
        humidity = st.slider("hum_s", 0, 100, 60, 1, label_visibility="collapsed")
        hum_ph.markdown(f'<div class="amber-val">{humidity}%</div>', unsafe_allow_html=True)

        st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)

        # Square Footage
        st.markdown('<div class="field-lbl">Square Footage</div>', unsafe_allow_html=True)
        sqft = st.number_input("sqft_i", 500, 10000, 2500, 100, label_visibility="collapsed")

    with right:
        # Occupancy
        st.markdown('<div class="field-lbl">Occupancy (People)</div>', unsafe_allow_html=True)
        occupants = st.number_input("occ_i", 1, 20, 4, 1, label_visibility="collapsed")

        st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)

        # HVAC + Lighting toggles side by side
        hv_col, lt_col = st.columns(2, gap="small")
        with hv_col:
            st.markdown("""
            <div style="background:#2E343D;border:1px solid #3A3F49;border-radius:10px;padding:10px 12px;margin-bottom:4px">
              <div style="font-size:11px;font-weight:600;color:#F4F2F2;margin-bottom:6px">Heavy HVAC Usage</div>
            """, unsafe_allow_html=True)
            hvac_on = st.toggle("hvac_t", value=True, label_visibility="collapsed")
            st.markdown("</div>", unsafe_allow_html=True)

        with lt_col:
            st.markdown("""
            <div style="background:#2E343D;border:1px solid #3A3F49;border-radius:10px;padding:10px 12px;margin-bottom:4px">
              <div style="font-size:11px;font-weight:600;color:#F4F2F2;margin-bottom:6px">Heavy Lighting</div>
            """, unsafe_allow_html=True)
            lighting_on = st.toggle("lit_t", value=False, label_visibility="collapsed")
            st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)

        # Target Coverage
        rl, rr = st.columns([7, 3])
        with rl: st.markdown('<div class="field-lbl">Target Coverage</div>', unsafe_allow_html=True)
        with rr: ren_ph = st.empty()
        ren_pct = st.slider("ren_s", 0, 100, 80, 5, label_visibility="collapsed")
        ren_ph.markdown(f'<div class="amber-val">{ren_pct}%</div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)  # /input-card


    # ══════════════════════════════════════════════════════════════════════════════
    #  PANEL TYPE SECTION (always visible)
    # ══════════════════════════════════════════════════════════════════════════════
    st.markdown("""
    <div class="section-head">
      <h2>Choose Panel Type</h2>
      <p>Select the technology tier that fits your budget and climate needs.</p>
    </div>
    """, unsafe_allow_html=True)

    # Hidden selectbox drives card highlight
    tier_choice = st.selectbox(
        "tier_sel",
        ["Mainstream Tier", "Entry Tier", "Premium Tier"],
        index=0,
        label_visibility="collapsed",
    )
    is_entry      = tier_choice == "Entry Tier"
    is_mainstream = tier_choice == "Mainstream Tier"
    is_premium    = tier_choice == "Premium Tier"

    cards_html = f"""
    <div class="tier-grid">
      {tier_html("Entry-Tier","P-Type","540–580W","","28–36",
        "Budget-friendly, good for standard homes.",
        "Longi, JA Solar", is_entry)}
      {tier_html("Mainstream Tier","N-Type TOPCon","580–615W","","38–43",
        "Best value, better heat performance for Pakistan's climate.",
        "Jinko, Canadian Solar", is_mainstream, recommended=True)}
      {tier_html("Premium Tier","N-Type Bifacial","615–670W","","42–48",
        "Highest efficiency, longer warranty.",
        "Trina, Risen", is_premium)}
    </div>
    """
    st.markdown(cards_html, unsafe_allow_html=True)

    # ── CTA — centered below panel cards ─────────────────────────────────────────
    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)
    _, cta_col, _ = st.columns([2, 3, 2])
    with cta_col:
        if st.button("Estimate My Panels", use_container_width=True):
            st.session_state.estimated = True


# ══════════════════════════════════════════════════════════════════════════════
#  RESULTS — Rendered centered underneath EVERYTHING!
# ══════════════════════════════════════════════════════════════════════════════
if st.session_state.estimated:

    scaled_ren = (ren_pct / 100.0) * 30.0

    raw_pred = predict_energy_consumption(model, {
        "Temperature":     float(temp),
        "Humidity":        float(humidity),
        "SquareFootage":   float(sqft),
        "Occupancy":       int(occupants),
        "RenewableEnergy": scaled_ren,
        "HVACUsage":       "On" if hvac_on else "Off",
        "LightingUsage":   "On" if lighting_on else "Off",
    })

    MAE   = 4.07
    lower = max(1, int(round(raw_pred - MAE)))
    upper = max(1, int(round(raw_pred + MAE)))

    if is_entry:
        p_watts, p_per_watt = 560, 32.0
    elif is_premium:
        p_watts, p_per_watt = 640, 45.0
    else:
        p_watts, p_per_watt = 598, 40.5

    lower_hw = lower * p_watts * p_per_watt
    upper_hw = upper * p_watts * p_per_watt

    lower_monthly = (lower * p_watts / 1000) * 120 * 40
    upper_monthly = (upper * p_watts / 1000) * 120 * 40

    st.markdown("<div style='height:32px'></div><hr>", unsafe_allow_html=True)
    st.markdown(f"""
<div class="results-wrap">
  <div class="res-left">
    <div class="res-eyebrow">Your Estimate</div>
    <div class="res-label">Estimated need:</div>
    <div class="res-number">{lower}–{upper} panels</div>
    <div class="res-caption">
      Range reflects typical model accuracy — actual<br>
      needs vary by home architecture and exact location.
    </div>
  </div>
  <div class="res-right">
    <div class="cost-lbl">Panel Cost Range (PKR)</div>
    <div class="cost-range">Rs. {lower_hw:,.0f} - {upper_hw:,.0f}</div>
    <div class="cost-note-box">
      Full installed system typically costs 1.5-2x panel cost alone (inverters, mounting, labor).
    </div>
    <div class="savings-lbl">⚡ Estimated Monthly Savings</div>
    <div class="savings-val">PKR {lower_monthly:,.0f} - {upper_monthly:,.0f}</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center;font-size:10px;color:#3A3F49;margin-top:40px;padding-top:16px;">
  Estimates for planning only. Actual needs depend on roof orientation, shading &amp; site conditions.
  Prices vary with USD/PKR rate — verify before purchasing.
</div>
""", unsafe_allow_html=True)
