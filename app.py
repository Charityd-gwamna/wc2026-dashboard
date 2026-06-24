import streamlit as st
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import poisson
import warnings
warnings.filterwarnings("ignore")

st.set_page_config(page_title="WC 2026 | Charity David", page_icon="⚽", layout="wide",
                   initial_sidebar_state="expanded")

# ── THEME ────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Dancing+Script:wght@700&family=Inter:wght@300;400;600;700&display=swap');

/* Global dark background */
[data-testid="stAppViewContainer"] { background-color: #0a0e1a; }
[data-testid="stSidebar"] { background-color: #0d1526; border-right: 1px solid #1e2d4a; }
[data-testid="stHeader"] { background-color: #0a0e1a; }
section[data-testid="stSidebar"] > div { padding-top: 0rem; }

/* Remove default padding */
.block-container { padding-top: 4rem; padding-left: 2rem; padding-right: 2rem; }

/* Hide streamlit top bar */
[data-testid="stHeader"] { display: none !important; }

/* Fix active sidebar button - override red */
[data-testid="stSidebar"] button { background-color: #151f35 !important; color: #8a9bc0 !important; border: 1px solid #1e2d4a !important; border-radius: 8px !important; box-shadow: none !important; }
[data-testid="stSidebar"] button:hover { background-color: #1a2540 !important; color: #ffffff !important; }
[data-testid="stSidebar"] button[kind="primary"] { background-color: #1e3a8a !important; color: #ffffff !important; border-color: #2a5abf !important; font-weight: 700 !important; }

/* Sidebar nav items */
.nav-item {
    padding: 0.6rem 1rem;
    border-radius: 8px;
    margin-bottom: 4px;
    cursor: pointer;
    color: #8a9bc0;
    font-family: 'Inter', sans-serif;
    font-size: 0.9rem;
    font-weight: 400;
    transition: all 0.2s;
}
.nav-item:hover { background: #1a2540; color: #ffffff; }
.nav-item-active { background: #1e3a8a; color: #ffffff; font-weight: 600; }
.nav-icon { margin-right: 8px; }

/* Sidebar button overrides */
[data-testid="stSidebar"] .stButton > button {
    background-color: #151f35 !important;
    color: #8a9bc0 !important;
    border: 1px solid #1e2d4a !important;
    border-radius: 8px !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.88rem !important;
    font-weight: 500 !important;
    text-align: left !important;
    box-shadow: none !important;
}
[data-testid="stSidebar"] .stButton > button:hover {
    background-color: #1a2540 !important;
    color: #ffffff !important;
    border-color: #2a4a8a !important;
}
[data-testid="stSidebar"] .stButton > button[kind="primary"] {
    background-color: #1e3a8a !important;
    color: #ffffff !important;
    border-color: #2a5abf !important;
    font-weight: 600 !important;
}

/* Dashboard title */
.dash-title {
    font-family: 'Inter', sans-serif;
    font-size: 2rem;
    font-weight: 700;
    color: #ffffff;
    line-height: 1.1;
    margin-bottom: 2px;
}
.dash-subtitle {
    font-family: 'Dancing Script', cursive;
    font-size: 1.4rem;
    color: #4a9eff;
    margin-bottom: 6px;
}
.dash-meta {
    font-family: 'Inter', sans-serif;
    font-size: 0.8rem;
    color: #5a7099;
    margin-bottom: 1.2rem;
}

/* Metric cards */
.metric-card {
    background: #111827;
    border: 1px solid #1e2d4a;
    border-radius: 12px;
    padding: 1.1rem 1.3rem;
    display: flex;
    align-items: center;
    gap: 1rem;
    margin-bottom: 1rem;
}
.metric-icon {
    font-size: 1.8rem;
    width: 48px;
    height: 48px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}
.metric-icon-blue  { background: #1a3a6b; }
.metric-icon-green { background: #0d3320; }
.metric-icon-purple{ background: #2d1b5e; }
.metric-icon-gold  { background: #3d2a00; }
.metric-val {
    font-family: 'Inter', sans-serif;
    font-size: 1.7rem;
    font-weight: 700;
    color: #ffffff;
    line-height: 1;
}
.metric-label {
    font-family: 'Inter', sans-serif;
    font-size: 0.72rem;
    color: #5a7099;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    margin-top: 3px;
}
.metric-sub {
    font-family: 'Inter', sans-serif;
    font-size: 0.75rem;
    color: #3a5080;
    margin-top: 1px;
}

/* Section headers */
.section-header {
    font-family: 'Inter', sans-serif;
    font-size: 0.85rem;
    font-weight: 600;
    color: #8a9bc0;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 0.8rem;
    display: flex;
    align-items: center;
    gap: 8px;
}

/* Fixture card */
.fixture-card {
    background: #111827;
    border: 1px solid #1e2d4a;
    border-radius: 10px;
    padding: 0.85rem 1.1rem;
    margin-bottom: 0.5rem;
    display: grid;
    grid-template-columns: 100px 1fr auto 1fr 130px;
    align-items: center;
    gap: 0.5rem;
}
.fixture-date {
    font-family: 'Inter', sans-serif;
    font-size: 0.72rem;
    color: #5a7099;
}
.fixture-team {
    font-family: 'Inter', sans-serif;
    font-size: 0.9rem;
    font-weight: 600;
    color: #ffffff;
}
.fixture-team-away { text-align: right; }
.fixture-vs {
    font-family: 'Inter', sans-serif;
    font-size: 0.75rem;
    color: #3a5080;
    text-align: center;
}
.fixture-prob {
    font-family: 'Inter', sans-serif;
    font-size: 0.8rem;
    color: #4a9eff;
    font-weight: 600;
}
.fixture-prob-away { color: #ef4444; }
.fixture-draw-prob { color: #f59e0b; }
.prob-bar-wrap { width: 100%; height: 6px; background: #1e2d4a; border-radius: 3px; margin-top: 3px; }
.prob-bar-home { height: 6px; background: #22c55e; border-radius: 3px; }

/* Result card */
.result-card {
    background: #111827;
    border: 1px solid #1e2d4a;
    border-radius: 10px;
    padding: 0.75rem 1.1rem;
    margin-bottom: 0.4rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
}
.result-score {
    font-family: 'Inter', sans-serif;
    font-size: 1.1rem;
    font-weight: 700;
    color: #ffffff;
    text-align: center;
    min-width: 60px;
}
.result-team { font-family: 'Inter', sans-serif; font-size: 0.88rem; font-weight: 600; color: #c8d6f0; }
.result-team-home { text-align: right; }
.result-date { font-family: 'Inter', sans-serif; font-size: 0.7rem; color: #3a5080; }
.result-expected { font-family: 'Inter', sans-serif; font-size: 0.7rem; color: #3a5080; text-align: center; }
.result-diff-pos { font-size: 0.7rem; color: #22c55e; }
.result-diff-neg { font-size: 0.7rem; color: #ef4444; }

/* ELO table row */
.elo-row {
    display: flex;
    align-items: center;
    padding: 0.6rem 0.8rem;
    border-bottom: 1px solid #1a2236;
    font-family: 'Inter', sans-serif;
}
.elo-rank { width: 32px; font-size: 0.8rem; color: #5a7099; font-weight: 600; }
.elo-team { flex: 1; font-size: 0.88rem; color: #c8d6f0; font-weight: 500; }
.elo-val { width: 60px; text-align: right; font-size: 0.88rem; color: #4a9eff; font-weight: 700; }

/* Deep dive prob row */
.prob-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: #111827;
    border: 1px solid #1e2d4a;
    border-radius: 10px;
    padding: 1rem 1.5rem;
    margin-bottom: 0.8rem;
}
.prob-big { font-family:'Inter',sans-serif; font-size:2rem; font-weight:700; }
.prob-big-home { color: #22c55e; }
.prob-big-draw { color: #f59e0b; }
.prob-big-away { color: #ef4444; }
.prob-label { font-family:'Inter',sans-serif; font-size:0.72rem; color:#5a7099; text-transform:uppercase; letter-spacing:0.05em; }

/* Scoreline grid */
.scoreline-grid { display:flex; flex-wrap:wrap; gap:8px; margin-top:0.8rem; }
.scoreline-item {
    background:#111827; border:1px solid #1e2d4a; border-radius:8px;
    padding:0.5rem 0.8rem; text-align:center; min-width:70px;
    font-family:'Inter',sans-serif;
}
.scoreline-score { font-size:0.95rem; font-weight:700; color:#ffffff; }
.scoreline-pct { font-size:0.75rem; color:#4a9eff; margin-top:2px; }

/* WC logo area */
.wc-logo-text {
    font-family:'Inter',sans-serif; font-size:0.7rem; font-weight:700;
    color:#4a9eff; letter-spacing:0.1em; text-transform:uppercase;
}
.wc-year {
    font-family:'Inter',sans-serif; font-size:2.2rem; font-weight:900;
    color:#4a9eff; line-height:1;
}
.wc-hosts {
    font-family:'Inter',sans-serif; font-size:0.62rem; color:#5a7099;
    letter-spacing:0.08em;
}
.sidebar-divider { border-top:1px solid #1e2d4a; margin:0.8rem 0; }

/* matplotlib dark */
.stImage img { border-radius:8px; }

/* Page title */
.page-title {
    font-family:'Inter',sans-serif; font-size:1.1rem; font-weight:700;
    color:#ffffff; margin-bottom:0.2rem;
    display:flex; align-items:center; gap:8px;
}
.page-sub { font-family:'Inter',sans-serif; font-size:0.78rem; color:#5a7099; margin-bottom:1rem; }

/* Tabs override */
.stTabs [data-baseweb="tab-list"] { background:#111827; border-radius:8px; padding:4px; gap:4px; }
.stTabs [data-baseweb="tab"] { background:transparent; border-radius:6px; color:#5a7099; font-size:0.82rem; }
.stTabs [aria-selected="true"] { background:#1e3a8a !important; color:#ffffff !important; }

/* Dataframe */
[data-testid="stDataFrame"] { border-radius:8px; overflow:hidden; }

/* Hide streamlit branding */
#MainMenu {visibility:hidden;} footer {visibility:hidden;}
</style>
""", unsafe_allow_html=True)

# ── CONSTANTS ────────────────────────────────────────────────────────────────
RESULTS_URL  = "https://raw.githubusercontent.com/martj42/international_results/master/results.csv"
HOST_NATIONS = {"United States","USA","Canada","Mexico"}
NAME_MAP     = {"United States":"USA","IR Iran":"Iran","Korea Republic":"South Korea","Bosnia and Herzegovina":"Bosnia"}
STAGE_WEIGHT = {"group stage":1.0,"round of 32":1.1,"round of 16":1.2,
                "quarter-finals":1.3,"semi-finals":1.4,"third place":1.3,"final":1.5}

FLAGS = {
    "Brazil":"🇧🇷","France":"🇫🇷","Argentina":"🇦🇷","Spain":"🇪🇸","England":"🏴󠁧󠁢󠁥󠁮󠁧󠁿",
    "Germany":"🇩🇪","Netherlands":"🇳🇱","Portugal":"🇵🇹","Belgium":"🇧🇪","Italy":"🇮🇹",
    "Uruguay":"🇺🇾","Mexico":"🇲🇽","USA":"🇺🇸","Canada":"🇨🇦","Japan":"🇯🇵",
    "South Korea":"🇰🇷","Morocco":"🇲🇦","Senegal":"🇸🇳","Australia":"🇦🇺","Switzerland":"🇨🇭",
    "Poland":"🇵🇱","Croatia":"🇭🇷","Denmark":"🇩🇰","Sweden":"🇸🇪","Turkey":"🇹🇷",
    "Scotland":"🏴󠁧󠁢󠁳󠁣󠁴󠁿","Norway":"🇳🇴","Iran":"🇮🇷","Saudi Arabia":"🇸🇦","Qatar":"🇶🇦",
    "Ecuador":"🇪🇨","Colombia":"🇨🇴","Paraguay":"🇵🇾","Chile":"🇨🇱","Algeria":"🇩🇿",
    "Tunisia":"🇹🇳","Egypt":"🇪🇬","Ivory Coast":"🇨🇮","Ghana":"🇬🇭","Cameroon":"🇨🇲",
    "Haiti":"🇭🇹","Panama":"🇵🇦","Wales":"🏴󠁧󠁢󠁷󠁬󠁳󠁿","Serbia":"🇷🇸","Slovenia":"🇸🇮",
    "Czech Republic":"🇨🇿","Slovakia":"🇸🇰","Austria":"🇦🇹","Hungary":"🇭🇺","Romania":"🇷🇴",
    "Greece":"🇬🇷","Albania":"🇦🇱","Georgia":"🇬🇪","Ukraine":"🇺🇦","Kosovo":"🇽🇰",
    "Bolivia":"🇧🇴","Venezuela":"🇻🇪","Peru":"🇵🇪","Costa Rica":"🇨🇷","Honduras":"🇭🇳",
    "El Salvador":"🇸🇻","Guatemala":"🇬🇹","Cuba":"🇨🇺","Jamaica":"🇯🇲","Trinidad and Tobago":"🇹🇹",
    "Nigeria":"🇳🇬","Mali":"🇲🇱","Burkina Faso":"🇧🇫","Guinea":"🇬🇳","Cape Verde":"🇨🇻",
    "Libya":"🇱🇾","Congo DR":"🇨🇩","Mozambique":"🇲🇿","Zambia":"🇿🇲","Zimbabwe":"🇿🇼",
    "Tanzania":"🇹🇿","Uganda":"🇺🇬","Kenya":"🇰🇪","Ethiopia":"🇪🇹","Sudan":"🇸🇩",
    "Iraq":"🇮🇶","Jordan":"🇯🇴","Syria":"🇸🇾","Lebanon":"🇱🇧","Oman":"🇴🇲",
    "Bahrain":"🇧🇭","Kuwait":"🇰🇼","UAE":"🇦🇪","Palestine":"🇵🇸","Yemen":"🇾🇪",
    "China":"🇨🇳","India":"🇮🇳","Thailand":"🇹🇭","Vietnam":"🇻🇳","Indonesia":"🇮🇩",
    "Philippines":"🇵🇭","Malaysia":"🇲🇾","Singapore":"🇸🇬","Myanmar":"🇲🇲",
    "New Zealand":"🇳🇿","Fiji":"🇫🇯","Papua New Guinea":"🇵🇬",
}

COUNTRY_CODES = {
    "Brazil":"br","France":"fr","Argentina":"ar","Spain":"es","England":"gb-eng",
    "Germany":"de","Netherlands":"nl","Portugal":"pt","Belgium":"be","Italy":"it",
    "Uruguay":"uy","Mexico":"mx","USA":"us","Canada":"ca","Japan":"jp",
    "South Korea":"kr","Morocco":"ma","Senegal":"sn","Australia":"au","Switzerland":"ch",
    "Poland":"pl","Croatia":"hr","Denmark":"dk","Sweden":"se","Turkey":"tr",
    "Scotland":"gb-sct","Norway":"no","Iran":"ir","Saudi Arabia":"sa","Qatar":"qa",
    "Ecuador":"ec","Colombia":"co","Paraguay":"py","Chile":"cl","Algeria":"dz",
    "Tunisia":"tn","Egypt":"eg","Ivory Coast":"ci","Ghana":"gh","Cameroon":"cm",
    "Haiti":"ht","Panama":"pa","South Africa":"za","Czech Republic":"cz",
    "Serbia":"rs","Slovenia":"si","Slovakia":"sk","Austria":"at","Hungary":"hu",
    "Romania":"ro","Greece":"gr","Albania":"al","Georgia":"ge","Ukraine":"ua",
    "Bolivia":"bo","Venezuela":"ve","Peru":"pe","Costa Rica":"cr","Honduras":"hn",
    "Nigeria":"ng","Mali":"ml","Burkina Faso":"bf","Guinea":"gn","Cape Verde":"cv",
    "Iraq":"iq","Jordan":"jo","UAE":"ae","China":"cn","India":"in","Thailand":"th",
    "Vietnam":"vn","Indonesia":"id","New Zealand":"nz","Wales":"gb-wls",
    "Libya":"ly","DR Congo":"cd","Bosnia":"ba","Kenya":"ke","Zimbabwe":"zw",
}

def flag_img(team, size=20):
    code = COUNTRY_CODES.get(team)
    if code:
        return f'<img src="https://flagcdn.com/w{size}/{code}.png" style="height:{size}px;width:auto;border-radius:2px;vertical-align:middle;margin-right:4px" />'
    return f'<span style="font-size:0.65rem;background:#1e2d4a;color:#8a9bc0;padding:1px 4px;border-radius:3px;font-weight:600;margin-right:4px">{team[:2].upper()}</span>'

def flag(team):
    return flag_img(team)

# ── DATA ─────────────────────────────────────────────────────────────────────
@st.cache_data(ttl=300)
def load_all_results():
    df = pd.read_csv(RESULTS_URL)
    df["date"] = pd.to_datetime(df["date"])
    df["home_team"] = df["home_team"].replace(NAME_MAP)
    df["away_team"] = df["away_team"].replace(NAME_MAP)
    return df

@st.cache_data(ttl=300)
def get_wc2026(df):
    wc = df[(df["date"] >= "2026-06-11") & (df["tournament"] == "FIFA World Cup")].copy()
    return wc.dropna(subset=["home_score"]).copy(), wc[wc["home_score"].isna()].copy()

@st.cache_data(ttl=600)
def compute_elo(_df, k=32, initial=1500):
    elo = {}
    def get_e(t): return elo.get(t, initial)
    def exp_fn(ra, rb): return 1/(1+10**((rb-ra)/400))
    def kf(t):
        t = str(t).lower()
        if "world cup" in t: return k*1.5
        if any(x in t for x in ["nations","championship","copa","euro"]): return k*1.2
        return k
    for _, r in _df.iterrows():
        if pd.isna(r.get("home_score")) or pd.isna(r.get("away_score")): continue
        h, a = r["home_team"], r["away_team"]
        hs, as_ = float(r["home_score"]), float(r["away_score"])
        rh, ra = get_e(h), get_e(a)
        eh, ea = exp_fn(rh, ra), exp_fn(ra, rh)
        sh, sa = (1,0) if hs>as_ else (0,1) if hs<as_ else (0.5,0.5)
        K = kf(r.get("tournament",""))
        elo[h] = rh + K*(sh-eh); elo[a] = ra + K*(sa-ea)
    return elo

def team_form(team, df, n=10):
    mask = (df["home_team"]==team)|(df["away_team"]==team)
    played = df[mask & df["home_score"].notna()].tail(n)
    sc, cc, fm = [], [], []
    for _, r in played.iterrows():
        if r["home_team"]==team:
            sc.append(r["home_score"]); cc.append(r["away_score"])
            fm.append("W" if r["home_score"]>r["away_score"] else "D" if r["home_score"]==r["away_score"] else "L")
        else:
            sc.append(r["away_score"]); cc.append(r["home_score"])
            fm.append("W" if r["away_score"]>r["home_score"] else "D" if r["home_score"]==r["away_score"] else "L")
    return {"avg_scored":round(np.mean(sc),2) if sc else 1.2,
            "avg_conceded":round(np.mean(cc),2) if cc else 1.2,"form":fm}

def h2h(home, away, df, n=10):
    mask=((df["home_team"]==home)&(df["away_team"]==away))|((df["home_team"]==away)&(df["away_team"]==home))
    games = df[mask & df["home_score"].notna()].tail(n)
    hw, aw, d = 0, 0, 0
    for _, r in games.iterrows():
        hs = r["home_score"] if r["home_team"]==home else r["away_score"]
        as_ = r["away_score"] if r["home_team"]==home else r["home_score"]
        if hs>as_: hw+=1
        elif hs<as_: aw+=1
        else: d+=1
    return {"home_wins":hw,"away_wins":aw,"draws":d,"total":hw+aw+d}

def predict(home, away, df, elo, stage="group stage", home_adv=False):
    hf = team_form(home, df); af = team_form(away, df)
    lh, la = hf["avg_scored"], af["avg_scored"]
    eh, ea = elo.get(home,1500), elo.get(away,1500)
    diff = eh - ea
    lh *= 1+np.clip(diff/4000,-0.15,0.15)
    la *= 1-np.clip(diff/4000,-0.15,0.15)
    if home_adv: lh *= 1.08
    rec = h2h(home, away, df)
    if rec["total"]>0:
        wr = rec["home_wins"]/rec["total"]
        lh *= 1+(wr-0.5)*0.10; la *= 1+((1-wr)-0.5)*0.10
    lh = (lh+af["avg_conceded"])/2; la = (la+hf["avg_conceded"])/2
    sw = STAGE_WEIGHT.get(stage.lower(),1.0)
    lh = max(lh*sw,0.3); la = max(la*sw,0.3)
    hw, d, aw = 0.0, 0.0, 0.0; sl = {}
    for h in range(8):
        for a in range(8):
            p = poisson.pmf(h,lh)*poisson.pmf(a,la); sl[(h,a)] = p
            if h>a: hw+=p
            elif h==a: d+=p
            else: aw+=p
    t = hw+d+aw
    return {"home_win":round(hw/t*100,1),"draw":round(d/t*100,1),"away_win":round(aw/t*100,1),
            "lh":round(lh,2),"la":round(la,2),"eh":round(eh),"ea":round(ea),
            "fh":hf["form"],"fa":af["form"],"h2h":rec,"sl":sl,"stage":stage}

def form_str(f): return " ".join({"W":"✅","D":"🟡","L":"❌"}.get(x,"?") for x in f[-5:])

def dark_fig(w=14, h=5):
    fig, ax = plt.subplots(figsize=(w,h))
    fig.patch.set_facecolor("#111827")
    ax.set_facecolor("#111827")
    ax.tick_params(colors="#8a9bc0"); ax.xaxis.label.set_color("#8a9bc0"); ax.yaxis.label.set_color("#8a9bc0")
    for spine in ax.spines.values(): spine.set_edgecolor("#1e2d4a")
    ax.title.set_color("#ffffff")
    return fig, ax

def plot_match_dark(home, away, r):
    fig = plt.figure(figsize=(14,4), facecolor="#111827")
    ax1 = fig.add_subplot(1,2,1)
    ax1.set_facecolor("#111827")
    vals = [r["home_win"], r["draw"], r["away_win"]]
    labels = [home, "Draw", away]
    colors = ["#22c55e","#f59e0b","#4a9eff"]
    bars = ax1.barh(labels, vals, color=colors, height=0.5, edgecolor="none")
    for b, v in zip(bars, vals):
        ax1.text(b.get_width()+1, b.get_y()+b.get_height()/2, f"{v}%",
                 va="center", fontsize=11, fontweight="bold", color="#ffffff")
    ax1.set_xlim(0, max(vals)+18); ax1.set_facecolor("#111827")
    ax1.tick_params(colors="#8a9bc0"); ax1.set_xlabel("Probability (%)", color="#8a9bc0")
    ax1.set_title("Win Probabilities", fontweight="bold", color="#ffffff")
    ax1.axvline(33.3, color="#1e2d4a", linestyle=":", alpha=0.8)
    for spine in ax1.spines.values(): spine.set_edgecolor("#1e2d4a")
    ax2 = fig.add_subplot(1,2,2)
    ax2.set_facecolor("#111827")
    grid = np.zeros((6,6))
    for h in range(6):
        for a in range(6): grid[h][a] = r["sl"].get((h,a),0)*100
    im = ax2.imshow(grid, cmap="Blues", aspect="auto")
    ax2.set_xticks(range(6)); ax2.set_yticks(range(6))
    ax2.set_xticklabels(range(6), color="#8a9bc0")
    ax2.set_yticklabels(range(6), color="#8a9bc0")
    ax2.set_xlabel(f"{away} goals", color="#8a9bc0"); ax2.set_ylabel(f"{home} goals", color="#8a9bc0")
    ax2.set_title("Scoreline Heatmap (%)", fontweight="bold", color="#ffffff")
    for h in range(6):
        for a in range(6):
            ax2.text(a, h, f"{grid[h][a]:.1f}", ha="center", va="center",
                     fontsize=8, color="white" if grid[h][a]>8 else "#8a9bc0")
    plt.colorbar(im, ax=ax2, shrink=0.8)
    for spine in ax2.spines.values(): spine.set_edgecolor("#1e2d4a")
    plt.tight_layout(pad=1.5)
    return fig

# ── LOAD DATA ────────────────────────────────────────────────────────────────
with st.spinner("Loading live data..."):
    all_res = load_all_results()
    completed, upcoming = get_wc2026(all_res)

with st.spinner("Computing ELO ratings..."):
    elo = compute_elo(all_res)

# ── SIDEBAR ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='padding:1.2rem 1rem 0.8rem 1rem;'>
        <div class='wc-logo-text'>FIFA WORLD CUP</div>
        <div class='wc-year'>2026</div>
        <div class='wc-hosts'>USA • CANADA • MEXICO</div>
    </div>
    <div class='sidebar-divider'></div>
    """, unsafe_allow_html=True)

    pages = {
        "Overview": "🏠",
        "Upcoming Fixtures": "📅",
        "Completed Results": "✅",
        "Deep Dive": "🔍",
        "ELO Rankings": "🏆",
    }
    if "page" not in st.session_state:
        st.session_state.page = "Overview"

    for pg, icon in pages.items():
        active = "nav-item-active" if st.session_state.page == pg else ""
        if st.button(f"{icon}  {pg}", key=f"nav_{pg}",
                     use_container_width=True,
                     type="primary" if st.session_state.page == pg else "secondary"):
            st.session_state.page = pg
            st.rerun()

    st.markdown("<div class='sidebar-divider'></div>", unsafe_allow_html=True)
    st.markdown("""
    <div style='padding:0.5rem 1rem; font-family:Inter,sans-serif; font-size:0.72rem; color:#3a5080;'>
        Powered by: Poisson + ELO + Form + H2H + Stage<br>
        Data refreshes every 5 minutes
    </div>
    """, unsafe_allow_html=True)

page = st.session_state.page

# ── HEADER ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class='dash-title'>2026 FIFA World Cup Prediction Dashboard</div>
<div class='dash-subtitle'>by Charity David</div>
<div class='dash-meta'>● Live data refreshes every 5 minutes &nbsp;&nbsp; Powered by: Poisson + ELO + Form + H2H + Stage</div>
""", unsafe_allow_html=True)

# ── OVERVIEW PAGE ─────────────────────────────────────────────────────────────
if page == "Overview":
    total_goals = int(completed["home_score"].sum() + completed["away_score"].sum()) if len(completed)>0 else 0
    avg_goals = round(total_goals/len(completed),2) if len(completed)>0 else 0

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(f"""<div class='metric-card'>
            <div class='metric-icon metric-icon-blue'>⚽</div>
            <div><div class='metric-val'>{len(completed)}</div>
            <div class='metric-label'>Matches Played</div>
            <div class='metric-sub'>Completed</div></div></div>""", unsafe_allow_html=True)
    with c2:
        st.markdown(f"""<div class='metric-card'>
            <div class='metric-icon metric-icon-green'>📅</div>
            <div><div class='metric-val'>{len(upcoming)}</div>
            <div class='metric-label'>Upcoming Fixtures</div>
            <div class='metric-sub'>To be played</div></div></div>""", unsafe_allow_html=True)
    with c3:
        st.markdown(f"""<div class='metric-card'>
            <div class='metric-icon metric-icon-purple'>👥</div>
            <div><div class='metric-val'>48</div>
            <div class='metric-label'>Teams</div>
            <div class='metric-sub'>Qualified</div></div></div>""", unsafe_allow_html=True)
    with c4:
        st.markdown(f"""<div class='metric-card'>
            <div class='metric-icon metric-icon-gold'>🌍</div>
            <div><div class='metric-val'>48</div>
            <div class='metric-label'>Nations Tracked</div>
            <div class='metric-sub'>Qualified teams</div></div></div>""", unsafe_allow_html=True)

    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)
    col_left, col_right = st.columns([3,2])

    with col_left:
        st.markdown("<div class='section-header'>📅 UPCOMING FIXTURES</div>", unsafe_allow_html=True)
        if len(upcoming)==0:
            st.info("✅ All fixtures in the dataset have been played.")
        else:
            for _, row in upcoming.head(5).iterrows():
                hm, aw = row["home_team"], row["away_team"]
                ha = hm in HOST_NATIONS or aw in HOST_NATIONS
                r = predict(hm, aw, all_res, elo, stage="group stage", home_adv=ha)
                pred_h = round(r["lh"]); pred_a = round(r["la"])
                st.markdown(f"""
                <div class='fixture-card'>
                    <div>
                        <div class='fixture-date'>📅 {row['date'].strftime('%b %d, %Y')}</div>
                        <div class='fixture-date'>Group Stage</div>
                    </div>
                    <div>
                        <div class='fixture-team'>{flag(hm)} {hm}</div>
                        <div class='fixture-prob'>{r['home_win']}%</div>
                    </div>
                    <div class='fixture-vs'>VS<br><small style='color:#f59e0b'>{r['draw']}%<br>DRAW</small></div>
                    <div style='text-align:right'>
                        <div class='fixture-team fixture-team-away'>{aw} {flag(aw)}</div>
                        <div class='fixture-prob fixture-prob-away' style='text-align:right'>{r['away_win']}%</div>
                    </div>
                    <div style='text-align:center'>
                        <div style='font-size:0.7rem;color:#5a7099;'>PREDICTED SCORE</div>
                        <div style='font-size:1rem;font-weight:700;color:#4a9eff;'>{pred_h} – {pred_a}</div>
                    </div>
                </div>""", unsafe_allow_html=True)

        st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
        st.markdown("<div class='section-header'>✅ COMPLETED RESULTS</div>", unsafe_allow_html=True)
        if len(completed)==0:
            st.info("No completed matches yet.")
        else:
            for _, row in completed.tail(5).iloc[::-1].iterrows():
                hm, aw = row["home_team"], row["away_team"]
                hs, as_ = int(row["home_score"]), int(row["away_score"])
                r = predict(hm, aw, all_res, elo, stage="group stage")
                exp_h, exp_a = r["lh"], r["la"]
                diff = (hs - as_) - (exp_h - exp_a)
                diff_str = f"+{diff:.1f}" if diff>0 else f"{diff:.1f}"
                diff_class = "result-diff-pos" if diff>=0 else "result-diff-neg"
                st.markdown(f"""
                <div class='result-card'>
                    <div class='result-date'>{row['date'].strftime('%b %d')}</div>
                    <div class='result-team result-team-home'>{flag(hm)} {hm}</div>
                    <div>
                        <div class='result-score'>{hs} – {as_}</div>
                        <div class='result-expected'>xG: {exp_h:.1f}–{exp_a:.1f}</div>
                    </div>
                    <div class='result-team'>{aw} {flag(aw)}</div>
                    <div class='{diff_class}'>{diff_str}</div>
                </div>""", unsafe_allow_html=True)

    with col_right:
        st.markdown("<div class='section-header'>🏆 ELO RANKINGS</div>", unsafe_allow_html=True)
        wc_teams = ["Brazil","France","Argentina","Spain","England","Germany","Netherlands","Portugal",
                    "Belgium","Italy","Uruguay","Mexico","USA","Canada","Japan","South Korea","Morocco",
                    "Senegal","Australia","Switzerland","Poland","Croatia","Denmark","Sweden","Turkey",
                    "Scotland","Norway","Iran","Saudi Arabia","Qatar","Ecuador","Colombia","Paraguay",
                    "Chile","Algeria","Tunisia","Egypt","Ivory Coast","Ghana","Cameroon","Haiti","Panama"]
        elo_rows = [(t, round(elo[t])) for t in wc_teams if t in elo]
        elo_rows.sort(key=lambda x:-x[1])
        st.markdown("<div style='background:#111827;border:1px solid #1e2d4a;border-radius:10px;overflow:hidden;'>", unsafe_allow_html=True)
        for i, (team, rating) in enumerate(elo_rows[:10], 1):
            st.markdown(f"""<div class='elo-row'>
                <div class='elo-rank'>{i}</div>
                <div class='elo-team'>{flag(team)} {team}</div>
                <div class='elo-val'>{rating}</div>
            </div>""", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

# ── UPCOMING FIXTURES PAGE ────────────────────────────────────────────────────
elif page == "Upcoming Fixtures":
    st.markdown("<div class='page-title'>📅 Upcoming Fixtures</div>", unsafe_allow_html=True)
    stage = st.selectbox("Tournament Stage", list(STAGE_WEIGHT.keys()), index=0)
    if len(upcoming)==0:
        st.info("✅ All fixtures in the dataset have been played. Results are live in Completed Results.")
    else:
        rows = []
        for _, row in upcoming.head(20).iterrows():
            hm, aw = row["home_team"], row["away_team"]
            ha = hm in HOST_NATIONS or aw in HOST_NATIONS
            r = predict(hm, aw, all_res, elo, stage=stage, home_adv=ha)
            fav = (hm if r["home_win"]>r["away_win"] and r["home_win"]>r["draw"]
                   else aw if r["away_win"]>r["home_win"] and r["away_win"]>r["draw"] else "Draw")
            rows.append({"Date":row["date"].strftime("%d %b"),"Home":hm,
                         "H Win%":f"{r['home_win']}%","Draw%":f"{r['draw']}%","A Win%":f"{r['away_win']}%",
                         "Away":aw,"ELO H":r["eh"],"ELO A":r["ea"],
                         "Host":"✅" if ha else "—","Favourite":fav})
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

        st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
        fig, ax = dark_fig(14, len(rows)*0.65+2)
        labs = [f"{r['Home']} vs {r['Away']}" for r in rows]
        hw = [float(r["H Win%"].strip("%")) for r in rows]
        dw = [float(r["Draw%"].strip("%")) for r in rows]
        aw2 = [float(r["A Win%"].strip("%")) for r in rows]
        y = np.arange(len(labs))
        ax.barh(y, hw, color="#22c55e", label="Home win", height=0.6)
        ax.barh(y, dw, left=hw, color="#f59e0b", label="Draw", height=0.6)
        ax.barh(y, aw2, left=[h+d for h,d in zip(hw,dw)], color="#4a9eff", label="Away win", height=0.6)
        for i,(h,d,a) in enumerate(zip(hw,dw,aw2)):
            if h>8: ax.text(h/2,i,f"{h}%",ha="center",va="center",color="white",fontsize=8,fontweight="bold")
            if d>8: ax.text(h+d/2,i,f"{d}%",ha="center",va="center",color="white",fontsize=8)
            if a>8: ax.text(h+d+a/2,i,f"{a}%",ha="center",va="center",color="white",fontsize=8,fontweight="bold")
        ax.set_yticks(y); ax.set_yticklabels(labs, fontsize=9, color="#8a9bc0")
        ax.legend(loc="lower right", facecolor="#111827", labelcolor="#8a9bc0")
        ax.set_xlim(0,100); ax.set_title("Win Probability Overview", fontweight="bold")
        plt.tight_layout(); st.pyplot(fig); plt.close()

# ── COMPLETED RESULTS PAGE ────────────────────────────────────────────────────
elif page == "Completed Results":
    st.markdown("<div class='page-title'>✅ Completed Results — 2026 World Cup</div>", unsafe_allow_html=True)
    if len(completed)==0:
        st.info("No completed matches yet.")
    else:
        total_goals = int(completed["home_score"].sum()+completed["away_score"].sum())
        ca, cb, cc = st.columns(3)
        ca.metric("Total Goals", total_goals)
        cb.metric("Avg per Match", round(total_goals/len(completed),2))
        cc.metric("Matches Played", len(completed))
        st.markdown("<div style='height:0.8rem'></div>", unsafe_allow_html=True)
        for _, row in completed.iloc[::-1].iterrows():
            hm, aw = row["home_team"], row["away_team"]
            hs, as_ = int(row["home_score"]), int(row["away_score"])
            r = predict(hm, aw, all_res, elo, stage="group stage")
            exp_h, exp_a = r["lh"], r["la"]
            diff = (hs-as_)-(exp_h-exp_a)
            diff_str = f"+{diff:.1f}" if diff>0 else f"{diff:.1f}"
            diff_class = "result-diff-pos" if diff>=0 else "result-diff-neg"
            winner = hm if hs>as_ else aw if as_>hs else "Draw"
            st.markdown(f"""
            <div class='result-card'>
                <div class='result-date'>{row['date'].strftime('%b %d, %Y')}</div>
                <div class='result-team result-team-home'>{flag(hm)} {hm}</div>
                <div>
                    <div class='result-score'>{hs} – {as_}</div>
                    <div class='result-expected'>xG: {exp_h:.1f} – {exp_a:.1f}</div>
                </div>
                <div class='result-team'>{aw} {flag(aw)}</div>
                <div style='text-align:right'>
                    <div style='font-size:0.72rem;color:#5a7099;'>Winner</div>
                    <div style='font-size:0.82rem;font-weight:600;color:#22c55e;'>{winner}</div>
                    <div class='{diff_class}'>{diff_str}</div>
                </div>
            </div>""", unsafe_allow_html=True)

# ── DEEP DIVE PAGE ────────────────────────────────────────────────────────────
elif page == "Deep Dive":
    st.markdown("<div class='page-title'>🔍 Deep Dive — Any Fixture</div>", unsafe_allow_html=True)
    all_teams = sorted(set(all_res["home_team"].tolist()+all_res["away_team"].tolist()))
    col1, col2, col3 = st.columns(3)
    with col1: hp = st.selectbox("Home Team", all_teams, index=all_teams.index("Brazil") if "Brazil" in all_teams else 0)
    with col2: ap = st.selectbox("Away Team", all_teams, index=all_teams.index("France") if "France" in all_teams else 1)
    with col3: sp = st.selectbox("Stage", list(STAGE_WEIGHT.keys()), index=0)

    if hp==ap:
        st.warning("Select two different teams.")
    else:
        ha = hp in HOST_NATIONS or ap in HOST_NATIONS
        r = predict(hp, ap, all_res, elo, stage=sp, home_adv=ha)

        st.markdown(f"""
        <div class='prob-row'>
            <div style='text-align:center'>
                <div style='font-size:1.5rem'>{flag(hp)}</div>
                <div style='font-family:Inter,sans-serif;font-size:0.9rem;font-weight:600;color:#c8d6f0'>{hp}</div>
                <div style='font-family:Inter,sans-serif;font-size:0.75rem;color:#5a7099'>ELO {r['eh']}</div>
            </div>
            <div style='text-align:center'>
                <div class='prob-big prob-big-home'>{r['home_win']}%</div>
                <div class='prob-label'>Home Win</div>
            </div>
            <div style='text-align:center'>
                <div class='prob-big prob-big-draw'>{r['draw']}%</div>
                <div class='prob-label'>Draw</div>
            </div>
            <div style='text-align:center'>
                <div class='prob-big prob-big-away'>{r['away_win']}%</div>
                <div class='prob-label'>Away Win</div>
            </div>
            <div style='text-align:center'>
                <div style='font-size:1.5rem'>{flag(ap)}</div>
                <div style='font-family:Inter,sans-serif;font-size:0.9rem;font-weight:600;color:#c8d6f0'>{ap}</div>
                <div style='font-family:Inter,sans-serif;font-size:0.75rem;color:#5a7099'>ELO {r['ea']}</div>
            </div>
        </div>""", unsafe_allow_html=True)

        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown(f"""<div class='metric-card'>
                <div><div class='metric-label'>{hp} — Last 5 & xGoals</div>
                <div style='font-size:1.1rem;margin-top:4px'>{form_str(r['fh'])}</div>
                <div style='font-family:Inter;font-size:0.85rem;color:#4a9eff;margin-top:4px'>xGoals: {r['lh']}</div>
                </div></div>""", unsafe_allow_html=True)
        with col_b:
            st.markdown(f"""<div class='metric-card'>
                <div><div class='metric-label'>{ap} — Last 5 & xGoals</div>
                <div style='font-size:1.1rem;margin-top:4px'>{form_str(r['fa'])}</div>
                <div style='font-family:Inter;font-size:0.85rem;color:#ef4444;margin-top:4px'>xGoals: {r['la']}</div>
                </div></div>""", unsafe_allow_html=True)

        rec = r["h2h"]
        if rec["total"]>0:
            st.markdown(f"""<div class='metric-card'>
                <div><div class='metric-label'>HEAD TO HEAD (last {rec['total']} meetings)</div>
                <div style='font-family:Inter;font-size:0.9rem;color:#ffffff;margin-top:4px'>
                {flag(hp)} {hp} <span style='color:#22c55e;font-weight:700'>{rec['home_wins']}W</span>
                &nbsp;|&nbsp; <span style='color:#f59e0b;font-weight:700'>{rec['draws']}D</span>
                &nbsp;|&nbsp; <span style='color:#ef4444;font-weight:700'>{rec['away_wins']}W</span>
                {flag(ap)} {ap}</div></div></div>""", unsafe_allow_html=True)

        if ha: st.success(f"🏟️ Host nation advantage applied (+8% xGoals)")

        st.markdown("<div class='section-header' style='margin-top:1rem'>🎯 TOP SCORELINES</div>", unsafe_allow_html=True)
        top = sorted(r["sl"].items(), key=lambda x:-x[1])[:9]
        cols = st.columns(9)
        for col, ((h,a),p) in zip(cols, top):
            icon = "🟢" if h>a else "🟡" if h==a else "🔴"
            col.markdown(f"""<div class='scoreline-item'>
                <div class='scoreline-score'>{h}–{a} {icon}</div>
                <div class='scoreline-pct'>{p*100:.1f}%</div>
            </div>""", unsafe_allow_html=True)

        st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)
        st.pyplot(plot_match_dark(hp, ap, r)); plt.close()

# ── ELO RANKINGS PAGE ─────────────────────────────────────────────────────────
elif page == "ELO Rankings":
    st.markdown("<div class='page-title'>🏆 ELO Rankings — 2026 World Cup Teams</div>", unsafe_allow_html=True)
    wc_teams = ["Brazil","France","Argentina","Spain","England","Germany","Netherlands","Portugal",
                "Belgium","Italy","Uruguay","Mexico","USA","Canada","Japan","South Korea","Morocco",
                "Senegal","Australia","Switzerland","Poland","Croatia","Denmark","Sweden","Turkey",
                "Scotland","Norway","Iran","Saudi Arabia","Qatar","Ecuador","Colombia","Paraguay",
                "Chile","Algeria","Tunisia","Egypt","Ivory Coast","Ghana","Cameroon","Haiti","Panama"]
    rows = []
    for t in wc_teams:
        if t in elo:
            f = team_form(t, all_res, n=5)
            rows.append({"Team":t,"ELO":round(elo[t]),
                         "Last 5":" ".join({"W":"✅","D":"🟡","L":"❌"}.get(x,"?") for x in f["form"][-5:]) if f["form"] else "N/A",
                         "Avg Scored":f["avg_scored"],"Avg Conceded":f["avg_conceded"]})
    df_elo = pd.DataFrame(rows).sort_values("ELO",ascending=False).reset_index(drop=True)
    df_elo.index += 1
    st.dataframe(df_elo, use_container_width=True)

    st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
    top20 = df_elo.head(20)
    fig, ax = dark_fig(13, 7)
    team_names = [t.split(" ",1)[1] if " " in t else t for t in top20["Team"]]
    colors = ["#c9a227" if any(h in t for h in ["USA","Canada","Mexico"]) else "#4a9eff" for t in top20["Team"]]
    ax.barh(team_names[::-1], top20["ELO"].values[::-1], color=colors[::-1], edgecolor="none", height=0.7)
    ax.set_xlabel("ELO Rating"); ax.set_title("Top 20 Teams by ELO Rating  (Gold = Host Nations)", fontweight="bold")
    for i, (name, val) in enumerate(zip(team_names[::-1], top20["ELO"].values[::-1])):
        ax.text(val+5, i, str(val), va="center", fontsize=8, color="#8a9bc0")
    plt.tight_layout(); st.pyplot(fig); plt.close()

# ── FOOTER ───────────────────────────────────────────────────────────────────
st.markdown("<div style='height:1.5rem'></div>", unsafe_allow_html=True)
st.markdown("""
<div style='border-top:1px solid #1e2d4a;padding-top:0.8rem;
font-family:Inter,sans-serif;font-size:0.72rem;color:#3a5080;text-align:center;'>
Data: github.com/martj42/international_results &nbsp;|&nbsp; 
<span style='font-family:Dancing Script,cursive;font-size:0.9rem;color:#4a9eff'>Charity David</span>
&nbsp;|&nbsp; 2026 FIFA World Cup Prediction Dashboard
</div>""", unsafe_allow_html=True)
