"""
TradeFlow — Futuristic Glassmorphic Sentiment Trader Dashboard
"""
import random, time, math
from datetime import datetime, timedelta
from typing import TypedDict

import streamlit as st  # type: ignore[import]

st.set_page_config(
    page_title="TradeFlow — Sentiment Trader",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── CSS ─────────────────────────────────────────────────────────────────────
st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
:root{
  --g: hsl(145,80%,36%);--r:hsl(4,85%,52%);--b:hsl(210,85%,48%);
  --pk:hsl(320,80%,52%);--y:hsl(40,90%,45%);
  --gb:rgba(255,255,255,.75);--gb2:rgba(255,255,255,.9);
  --border:rgba(0,0,0,.09);--bh:rgba(0,0,0,.18);
  --txt:rgba(15,20,40,1);--muted:rgba(0,0,0,.85);
  --rad:16px;
}
html,body,[class*="st-"],[data-testid="stApp"],
[data-testid="stAppViewContainer"],[data-testid="stAppViewBlockContainer"],
section[data-testid="stMain"],.main,.block-container{
  background:transparent!important;font-family:'Inter',sans-serif!important;
  color:var(--txt)!important;margin:0;padding:0;
}
[data-testid="stAppViewContainer"]{
  background:#f0f2f8 fixed!important;
}
#MainMenu,header,footer,[data-testid="stToolbar"],
[data-testid="stDecoration"],[data-testid="stStatusWidget"]{display:none!important;}
.block-container{padding:0!important;max-width:100%!important;}
/* Glass card */
.gc{
  background:var(--gb);backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);
  border:1px solid var(--border);border-radius:var(--rad);
  transition:transform .25s ease,border-color .25s ease,box-shadow .25s ease;
  padding:1.25rem;
}
.gc:hover{transform:translateY(-4px);border-color:var(--bh);box-shadow:0 8px 32px rgba(0,0,0,.12);}
.gc.g:hover{box-shadow:0 8px 32px rgba(0,0,0,.12),0 0 20px hsla(145,80%,36%,.15);border-color:hsla(145,80%,36%,.4)!important;}
.gc.b:hover{box-shadow:0 8px 32px rgba(0,0,0,.12),0 0 20px hsla(210,85%,48%,.15);border-color:hsla(210,85%,48%,.4)!important;}
.gc.pk:hover{box-shadow:0 8px 32px rgba(0,0,0,.12),0 0 20px hsla(320,80%,52%,.15);border-color:hsla(320,80%,52%,.4)!important;}
.gc.y:hover{box-shadow:0 8px 32px rgba(0,0,0,.12),0 0 20px hsla(40,90%,45%,.15);border-color:hsla(40,90%,45%,.4)!important;}
/* Navbar */
.nav{
  background:rgba(45,48,55,.96);backdrop-filter:blur(24px);
  border-bottom:1px solid rgba(0,0,0,.25);
  padding:0 1.75rem;height:58px;
  display:flex;align-items:center;justify-content:space-between;
  position:sticky;top:0;z-index:999;
}
.brand{
  font-size:.9rem;font-weight:800;letter-spacing:.18em;
  color:#ffffff;
  -webkit-text-fill-color:#ffffff;
}
.navbtn{
  background:none;border:none;cursor:pointer;color:rgba(255,255,255,.55);
  font-size:.73rem;font-weight:500;padding:.35rem .75rem;border-radius:8px;
  transition:background .2s,color .2s;font-family:'Inter',sans-serif;
}
.navbtn.active,.navbtn:hover{background:rgba(255,255,255,.12);color:rgba(255,255,255,.95);}
.livebadge{
  display:flex;align-items:center;gap:.4rem;
  background:rgba(0,255,127,.07);border:1px solid rgba(0,255,127,.25);
  border-radius:99px;padding:.22rem .7rem;
  font-size:.62rem;font-weight:700;color:var(--g);
  font-family:'JetBrains Mono',monospace;
}
.dot{width:6px;height:6px;border-radius:50%;background:var(--g);animation:pdot 2s ease-in-out infinite;}
.avatar{
  width:30px;height:30px;border-radius:50%;
  background:linear-gradient(135deg,var(--g),var(--b));
  display:flex;align-items:center;justify-content:center;
  font-weight:800;font-size:.65rem;color:#0f0f1a;
}
/* Pulse bar */
.pbar{
  display:flex;align-items:center;justify-content:space-between;
  padding:.65rem 1.5rem;
  background:rgba(255,255,255,.8);border-bottom:1px solid rgba(0,0,0,.07);
  flex-wrap:wrap;gap:1rem;
}
.pstat-lbl{font-size:.53rem;color:var(--muted);text-transform:uppercase;letter-spacing:.1em;}
.pstat-val{font-family:'JetBrains Mono',monospace;font-size:.82rem;font-weight:700;margin-top:.1rem;color:var(--txt);}
/* Section label */
.slbl{
  font-size:.58rem;font-weight:700;letter-spacing:.15em;text-transform:uppercase;
  color:var(--muted);display:flex;align-items:center;gap:.4rem;margin-bottom:.9rem;
}
.sdot{width:4px;height:4px;border-radius:50%;display:inline-block;flex-shrink:0;}
/* Oracle stream */
.oracle{
  background:rgba(6,6,16,.96);backdrop-filter:blur(20px);
  border:1px solid rgba(255,255,255,.08);border-radius:var(--rad);
  display:flex;flex-direction:column;
  height:calc(100vh - 90px);min-height:640px;overflow:hidden;
  transition:border-color .4s,box-shadow .4s;
}
.oracle.buy{border-color:rgba(0,255,127,.35);box-shadow:0 0 32px rgba(0,255,127,.15),inset 0 0 24px rgba(0,255,127,.04);}
.oracle.sell{border-color:rgba(255,60,60,.35);box-shadow:0 0 32px rgba(255,60,60,.15),inset 0 0 24px rgba(255,60,60,.04);}
.oh{
  padding:.8rem 1rem;border-bottom:1px solid rgba(255,255,255,.07);
  background:rgba(10,10,22,.9);
  display:flex;align-items:center;justify-content:space-between;
}
.otitle{
  font-family:'JetBrains Mono',monospace;font-size:.58rem;font-weight:700;
  letter-spacing:.18em;text-transform:uppercase;color:rgba(255,255,255,.95);
  display:flex;align-items:center;gap:.5rem;
}
.obody{flex:1;overflow-y:auto;padding:.6rem;min-height:0;}
.obody::-webkit-scrollbar{width:3px;}
.obody::-webkit-scrollbar-thumb{background:rgba(255,255,255,.12);border-radius:99px;}
.ofooter{
  padding:.45rem 1rem;border-top:1px solid rgba(255,255,255,.07);
  background:rgba(10,10,22,.9);
  display:flex;justify-content:space-between;
  font-size:.52rem;font-family:'JetBrains Mono',monospace;color:rgba(255,255,255,.25);
}
.lr{
  display:flex;align-items:flex-start;gap:.45rem;
  padding:.32rem .48rem;border-radius:7px;margin-bottom:2px;
  transition:background .2s;font-family:'JetBrains Mono',monospace;
}
.lr:hover{background:rgba(255,255,255,.05);}
.lts{font-size:.5rem;color:rgba(255,255,255,.22);white-space:nowrap;margin-top:2px;flex-shrink:0;}
.lcat{font-size:.5rem;font-weight:700;white-space:nowrap;margin-top:2px;flex-shrink:0;}
.lmsg{font-size:.6rem;color:rgba(255,255,255,.62);line-height:1.45;word-break:break-word;}
.cI{color:hsl(145,100%,55%);}
.cB{color:hsl(320,100%,72%);}
.cR{color:hsl(4,100%,65%);}
.cD{color:hsl(45,100%,65%);}
.mBuy{color:hsl(145,100%,55%)!important;font-weight:700;}
.mSell{color:hsl(4,100%,65%)!important;font-weight:700;}
/* Feed */
.fitem{padding:.55rem .7rem;border-radius:10px;transition:background .2s;}
.fitem:hover{background:rgba(0,0,0,.04);}
.fitem.new{border-left:2px solid var(--g);background:rgba(0,180,90,.04);}
/* Signal */
.sig{font-family:'JetBrains Mono',monospace;font-size:3.5rem;font-weight:900;letter-spacing:-.05em;line-height:1;}
.conf-track{height:5px;background:rgba(0,0,0,.08);border-radius:99px;overflow:hidden;margin-top:.6rem;}
.conf-fill{height:100%;border-radius:99px;transition:width .7s ease;}
/* Risk bars */
.rbars{display:flex;gap:3px;align-items:flex-end;height:44px;}
.rbar{flex:1;border-radius:2px;transition:all .3s;}
/* Ledger */
.ldg{width:100%;font-size:.67rem;border-collapse:collapse;}
.ldg th{text-align:left;padding:.4rem .55rem .4rem 0;font-size:.54rem;color:var(--muted);text-transform:uppercase;letter-spacing:.1em;font-weight:600;}
.ldg th.r{text-align:right;}
.ldg td{padding:.52rem .55rem .52rem 0;border-top:1px solid rgba(0,0,0,.06);font-family:'JetBrains Mono',monospace;}
.ldg td.r{text-align:right;}
.ldg tr:hover td{background:rgba(0,0,0,.03);}
.bdg{font-size:.5rem;font-weight:700;padding:.12rem .38rem;border-radius:4px;font-family:'JetBrains Mono',monospace;}
/* Quick stats */
.qs{display:grid;grid-template-columns:1fr 1fr;gap:.85rem;}
.qslbl{font-size:.54rem;text-transform:uppercase;letter-spacing:.1em;color:var(--muted);margin-bottom:.18rem;}
.qsval{font-family:'JetBrains Mono',monospace;font-size:1.1rem;font-weight:700;}
/* Utility */
.mono{font-family:'JetBrains Mono',monospace!important;}
.tg{color:hsl(145,100%,55%)!important;} .tr{color:hsl(4,100%,65%)!important;}
.tb{color:hsl(210,100%,65%)!important;} .ty{color:hsl(45,100%,65%)!important;}
.tm{color:var(--muted)!important;}
/* Animations */
@keyframes pdot{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.35;transform:scale(.75)}}
@keyframes glowG{0%,100%{box-shadow:0 0 0 0 rgba(0,255,127,0)}50%{box-shadow:0 0 28px 4px rgba(0,255,127,.14)}}
@keyframes glowR{0%,100%{box-shadow:0 0 0 0 rgba(255,60,60,0)}50%{box-shadow:0 0 28px 4px rgba(255,60,60,.14)}}
.agG{animation:glowG 2s ease-in-out infinite;}
.agR{animation:glowR 2s ease-in-out infinite;}
</style>
""", unsafe_allow_html=True)

# ── Data ────────────────────────────────────────────────────────────────────
_HEADS = [
    "Fed signals rate pause amid cooling inflation","NVDA surges on record AI chip demand",
    "Treasury yields drop on weak jobs data","AAPL announces $110B buyback program",
    "OPEC+ extends production cuts through Q3","Bitcoin ETF inflows hit $1.2B weekly record",
    "TSLA deliveries beat Q4 by 12%","JPM upgrades semiconductors to overweight",
    "ECB dovish commentary lifts European markets","Gold hits ATH amid geopolitical tensions",
    "META AI revenue beats consensus by 18%","China PMI signals manufacturing recovery",
]
_TICKS  = ["AAPL","NVDA","TSLA","MSFT","GOOGL","AMZN","META","JPM","BRK.B","SPY"]
_SRCS   = ["Reuters","Bloomberg","WSJ","CNBC","MarketWatch"]
_ORACLE : dict[str,list[str]] = {
    "INGEST":["Fetching 30d OHLCV for $AAPL...","Streaming Reuters — 14 articles queued",
              "Pulling $TSLA options chain from CBOE","Ingesting $NVDA pre-market volume",
              "Scraping SEC 8-K filings for $MSFT","WebSocket reconnect: Binance BTC/USDT",],
    "BRAIN":['VADER flagged "Surge" → DistilBERT...','DistilBERT confidence: 0.91 — Bullish',
             "NLP pipeline: 3 conflicting signals","Ensemble weighted avg: 0.76 (Positive)",
             "VADER score −0.34 on $TSLA — escalating","Cross-referencing RSI divergence",],
    "RISK":["Volatility 42% (STABLE). Proceeding...","σ: 0.0187 — within tolerance band",
            "Portfolio β: 1.12 — slightly aggressive","Max drawdown: −2.8% (OK, limit −5%)",
            "VaR(95%): $312.40 — acceptable","Kelly criterion suggests 8.2% sizing",],
    "DECISION":["Sentiment 0.82 → SIGNAL: BUY","HOLD — insufficient confidence (0.54)",
                "SIGNAL: SELL — bearish divergence","BUY blocked by Risk module (σ high)",
                "Paper trade: BUY 50 $AAPL @ $189.42","SIGNAL: BUY — alignment score: 0.91",],
}

def _feed(sid:int)->dict:
    return {"id":sid,"ticker":random.choice(_TICKS),"change":(random.random()-.45)*8,
            "headline":random.choice(_HEADS),"source":random.choice(_SRCS),
            "time":datetime.now().strftime("%H:%M:%S")}

def _hash()->str: return "0x"+"".join(random.choice("abcdef0123456789") for _ in range(12))

def _cat()->str:
    r=random.random()
    for c,w in [("INGEST",.35),("BRAIN",.3),("RISK",.2),("DECISION",.15)]:
        r-=w
        if r<0: return c
    return "INGEST"

def _seed_logs(now:datetime)->list[dict]:
    cats=["INGEST","BRAIN","RISK","DECISION"]
    return [{"id":i,"ts":(now-timedelta(seconds=(8-i)*3)).strftime("%H:%M:%S"),
             "cat":cats[i%4],"msg":random.choice(_ORACLE[cats[i%4]]),"hash":_hash()} for i in range(10)]

# ── Session State ────────────────────────────────────────────────────────────
def _init():
    d=st.session_state
    now=datetime.now()
    defaults={
        "si":67.4,"gauge":53.4,"model":"DistilBERT",
        "sig":"BUY","conf":72.7,"wallet":10933.60,"vol":0.23,
        "spark":[30+random.random()*40 for _ in range(32)],
        "feed":[_feed(i) for i in range(9)],
        "logs":_seed_logs(now),"last":time.time(),"tab":"dashboard",
    }
    for k,v in defaults.items():
        if k not in d: d[k]=v
_init()

def _tick():
    d=st.session_state
    d.si=max(0,min(100,d.si+(random.random()-.5)*2.5))
    d.gauge=max(0,min(100,d.gauge+(random.random()-.5)*5))
    d.model="DistilBERT" if random.random()>.3 else "VADER"
    r=random.random(); d.sig="BUY" if r>.6 else("HOLD" if r>.28 else "SELL")
    d.conf=50+random.random()*45
    d.wallet=max(8000,d.wallet+(random.random()-.45)*55)
    d.vol=max(.05,min(.95,d.vol+(random.random()-.5)*.09))
    last=d.spark[-1]; d.spark=d.spark[1:]+[max(8,min(92,last+(random.random()-.5)*11))]
    d.feed=[_feed(int(time.time()*1000))]+d.feed[:12]
    cat=_cat()
    d.logs=d.logs[-65:]+[{"id":len(d.logs),"ts":datetime.now().strftime("%H:%M:%S"),
                           "cat":cat,"msg":random.choice(_ORACLE[cat]),"hash":_hash()}]
    d.last=time.time()

if time.time()-st.session_state.last>2.4: _tick()

# ── Navbar ───────────────────────────────────────────────────────────────────
def navbar():
    items=[("dashboard","Dashboard"),("analytics","Analytics"),
           ("portfolio","Portfolio"),("history","History"),("research","Research")]
    act=st.session_state.tab
    btns="".join(f'<button class="navbtn{" active" if i==act else ""}">{l}</button>' for i,l in items)
    st.markdown(f"""
    <nav class="nav">
      <div style="display:flex;align-items:center;gap:1rem;">
        <span style="font-size:1.1rem;">⚡</span>
        <span class="brand">TRADEFLOW</span>
        <div style="width:1px;height:20px;background:rgba(255,255,255,.12);"></div>
        <div style="display:flex;gap:.2rem;">{btns}</div>
      </div>
      <div style="display:flex;align-items:center;gap:.85rem;">
        <div class="livebadge"><span class="dot"></span>LIVE</div>
        <div style="display:flex;align-items:center;gap:.5rem;
             background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.09);
             border-radius:10px;padding:.35rem .75rem;">
          <div class="avatar">JD</div>
          <div><div style="font-size:.73rem;font-weight:600;">John Doe</div>
               <div style="font-size:.57rem;color:var(--muted);">Pro Trader</div></div>
        </div>
      </div>
    </nav>""", unsafe_allow_html=True)

# ── Pulse bar ─────────────────────────────────────────────────────────────────
def pulse_bar():
    d=st.session_state; now=datetime.now().strftime("%H:%M:%S")
    pnl=d.wallet-10000; pct=(pnl/10000)*100; pc="tg" if pnl>=0 else "tr"
    sgc={"BUY":"tg","SELL":"tr","HOLD":"ty"}[d.sig]
    st.markdown(f"""
    <div class="pbar">
      <div><div class="pstat-lbl">System</div>
           <div class="pstat-val" style="color:hsl(145,100%,55%);">● ONLINE</div></div>
      <div><div class="pstat-lbl">Global Sentiment</div>
           <div class="pstat-val mono">{d.si:.1f}</div></div>
      <div><div class="pstat-lbl">Active Signal</div>
           <div class="pstat-val {sgc} mono">{d.sig}</div></div>
      <div><div class="pstat-lbl">Portfolio P&L</div>
           <div class="pstat-val {pc} mono">{'+' if pnl>=0 else ''}{pct:.2f}%</div></div>
      <div><div class="pstat-lbl">σ Volatility</div>
           <div class="pstat-val mono">{d.vol:.4f}</div></div>
      <div><div class="pstat-lbl">Time</div>
           <div class="pstat-val mono">{now}</div></div>
    </div>""", unsafe_allow_html=True)

# ── Feed ──────────────────────────────────────────────────────────────────────
def feed():
    items=st.session_state.feed; rows=""
    for i,it in enumerate(items):
        cls="fitem new" if i==0 else "fitem"
        c=it["change"]; ar="▲" if c>=0 else "▼"; col="tg" if c>=0 else "tr"
        rows+=f"""<div class="{cls}">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:.18rem;">
            <div style="display:flex;align-items:center;gap:.4rem;">
              <span class="mono" style="font-weight:700;font-size:.7rem;">{it['ticker']}</span>
              <span class="{col}" style="font-size:.65rem;font-weight:600;">{ar} {'+' if c>=0 else ''}{c:.2f}%</span>
            </div>
            <span class="mono tm" style="font-size:.56rem;">{it['time']}</span>
          </div>
          <p style="font-size:.66rem;color:rgba(232,234,240,.7);line-height:1.4;margin:.08rem 0;">{it['headline']}</p>
          <span class="tm" style="font-size:.56rem;">{it['source']}</span>
        </div>"""
    st.markdown(f"""
    <div class="gc pk" style="height:100%;">
      <div class="slbl"><span class="sdot" style="background:var(--pk);"></span>Live Data Stream</div>
      <div style="overflow-y:auto;max-height:310px;">{rows}</div>
    </div>""", unsafe_allow_html=True)

# ── Gauge ─────────────────────────────────────────────────────────────────────
def gauge():
    s=st.session_state.gauge; m=st.session_state.model
    col=("var(--g)" if s>=65 else("var(--r)" if s<=35 else "hsl(210,100%,65%)"))
    lbl=("Bullish" if s>=65 else("Bearish" if s<=35 else "Neutral"))
    cx,cy,R=110,105,88
    def P(deg): rad=math.radians(deg-180); return cx+R*math.cos(rad),cy+R*math.sin(rad)
    angle=(s/100)*180; nx,ny=P(angle)
    st.markdown(f"""
    <div class="gc b" style="height:100%;display:flex;flex-direction:column;">
      <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:.5rem;">
        <div class="slbl" style="margin-bottom:0;"><span class="sdot" style="background:var(--b);"></span>Sentiment Engine</div>
        <span class="mono" style="font-size:.58rem;font-weight:700;
          background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.12);
          padding:.15rem .5rem;border-radius:99px;color:rgba(255,255,255,.7);">{m}</span>
      </div>
      <div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;">
        <svg viewBox="0 0 220 120" style="width:100%;max-width:260px;">
          <defs>
            <filter id="gf"><feGaussianBlur stdDeviation="3" result="blur"/>
              <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
          </defs>
          <path d="M 22 105 A 88 88 0 0 1 198 105" fill="none" stroke="rgba(255,255,255,.07)" stroke-width="9" stroke-linecap="round"/>
          <path d="M 22 105 A 88 88 0 0 1 66 32"  fill="none" stroke="hsl(4,100%,62%)"    stroke-width="9" stroke-linecap="round" opacity=".25"/>
          <path d="M 66 32 A 88 88 0 0 1 154 32"  fill="none" stroke="hsl(210,100%,65%)" stroke-width="9" stroke-linecap="round" opacity=".25"/>
          <path d="M 154 32 A 88 88 0 0 1 198 105" fill="none" stroke="hsl(145,100%,50%)" stroke-width="9" stroke-linecap="round" opacity=".25"/>
          <line x1="{cx}" y1="{cy}" x2="{nx:.2f}" y2="{ny:.2f}"
                stroke="{col}" stroke-width="2.5" stroke-linecap="round" filter="url(#gf)"/>
          <circle cx="{cx}" cy="{cy}" r="5" fill="{col}" filter="url(#gf)"/>
          <circle cx="{cx}" cy="{cy}" r="3" fill="rgba(255,255,255,.9)"/>
        </svg>
        <div style="text-align:center;margin-top:.4rem;">
          <div class="mono" style="font-size:2.75rem;font-weight:700;color:{col};
            text-shadow:0 0 20px {col}40;">{s:.1f}</div>
          <div style="font-size:.88rem;font-weight:600;color:{col};">{lbl}</div>
          <div class="tm" style="font-size:.58rem;margin-top:.2rem;">Hybrid Sentiment Score</div>
        </div>
      </div>
    </div>""", unsafe_allow_html=True)

# ── Decision Matrix ───────────────────────────────────────────────────────────
def decision():
    sig=st.session_state.sig; conf=st.session_state.conf
    cfg={"BUY":{"col":"var(--g)","bg":"rgba(0,255,127,.07)","bdr":"rgba(0,255,127,.25)","cls":"agG","ico":"📈"},
         "SELL":{"col":"var(--r)","bg":"rgba(255,60,60,.07)",  "bdr":"rgba(255,60,60,.25)",  "cls":"agR","ico":"📉"},
         "HOLD":{"col":"hsl(45,100%,65%)","bg":"rgba(255,190,50,.06)","bdr":"rgba(255,190,50,.2)","cls":"","ico":"➖"}}[sig]
    bc=cfg['col']
    data=st.session_state.spark[-10:]; mn,mx=min(data),max(data); rng=(mx-mn) or 1
    pts=" ".join(f"{(i/9)*80:.1f},{20-((v-mn)/rng)*18:.1f}" for i,v in enumerate(data))
    st.markdown(f"""
    <div class="gc g {cfg['cls']}" style="height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;">
      <div class="slbl" style="justify-content:center;margin-bottom:1.25rem;">
        <span class="sdot" style="background:var(--g);"></span>Decision Matrix
      </div>
      <div style="background:{cfg['bg']};border:1px solid {cfg['bdr']};
           border-radius:14px;padding:1.75rem 2.75rem;display:inline-block;">
        <div style="display:flex;align-items:center;justify-content:center;gap:.7rem;">
          <span style="font-size:2rem;">{cfg['ico']}</span>
          <span class="sig" style="color:{cfg['col']};text-shadow:0 0 24px {cfg['col']}60;">{sig}</span>
        </div>
      </div>
      <div style="margin-top:1.1rem;width:100%;">
        <div class="tm" style="font-size:.65rem;margin-bottom:.2rem;">Confidence Score</div>
        <div class="mono" style="font-size:1.5rem;font-weight:700;color:{bc};">{conf:.1f}%</div>
        <div class="conf-track" style="max-width:180px;margin:.6rem auto 0;">
          <div class="conf-fill" style="width:{conf:.1f}%;background:{bc};
               box-shadow:0 0 8px {bc}80;"></div>
        </div>
        <svg viewBox="0 0 80 20" style="width:100%;max-width:140px;margin-top:.75rem;" preserveAspectRatio="none">
          <polyline points="{pts}" fill="none" stroke="{bc}" stroke-width="1.5"
                    stroke-linecap="round" stroke-linejoin="round" opacity=".8"/>
        </svg>
      </div>
    </div>""", unsafe_allow_html=True)

# ── Wallet ────────────────────────────────────────────────────────────────────
def wallet():
    v=st.session_state.wallet; pnl=v-10000; pct=(pnl/10000)*100
    pos=pnl>=0; col="var(--g)" if pos else "var(--r)"; s="+" if pos else ""; ic="↑" if pos else "↓"
    bw=min(100,max(5,(v/15000)*100))
    st.markdown(f"""
    <div class="gc y" style="height:100%;">
      <div class="slbl"><span class="sdot" style="background:var(--y);"></span>Paper Wallet</div>
      <div style="font-size:.58rem;color:var(--muted);margin-bottom:.2rem;">Current Valuation</div>
      <div class="mono" style="font-size:1.65rem;font-weight:700;
           text-shadow:0 0 16px {col}30;">${v:,.2f}</div>
      <div style="display:flex;gap:1.5rem;margin-top:.65rem;">
        <div>
          <div style="font-size:.57rem;color:var(--muted);">Starting Capital</div>
          <div class="mono tm" style="font-size:.76rem;">$10,000.00</div>
        </div>
        <div>
          <div style="font-size:.57rem;color:var(--muted);">Total P&amp;L</div>
          <div class="mono" style="font-size:.76rem;font-weight:600;color:{col};">
            {ic} {s}${pnl:.2f} ({s}{pct:.2f}%)</div>
        </div>
      </div>
      <div style="height:5px;background:rgba(255,255,255,.07);border-radius:99px;overflow:hidden;margin-top:.75rem;">
        <div style="height:100%;width:{bw:.1f}%;background:{col};border-radius:99px;
             box-shadow:0 0 10px {col}60;transition:width .7s;"></div>
      </div>
    </div>""", unsafe_allow_html=True)

# ── Risk ──────────────────────────────────────────────────────────────────────
def risk():
    v=st.session_state.vol
    rl="Low" if v<.3 else("Medium" if v<.6 else "High")
    rc={"Low":"var(--g)","Medium":"hsl(45,100%,65%)","High":"var(--r)"}[rl]
    rlbl={"Low":"LOW RISK","Medium":"MED RISK","High":"HIGH RISK"}[rl]
    bars=""
    for i in range(20):
        thr=i/20; act=v>=thr
        bc=("var(--g)" if thr<.3 else("hsl(45,100%,65%)" if thr<.6 else "var(--r)"))
        h=20+i*3.5; op=(0.75+(i/20)*.25) if act else .15
        bars+=f'<div class="rbar" style="height:{h:.0f}%;background:{"rgba(255,255,255,.08)" if not act else bc};opacity:{op:.2f};{"box-shadow:0 0 6px "+bc+"80;" if act else ""}"></div>'
    st.markdown(f"""
    <div class="gc" style="height:100%;">
      <div class="slbl"><span class="sdot" style="background:var(--r);"></span>Risk Meter</div>
      <div style="display:flex;align-items:flex-end;justify-content:space-between;margin-bottom:.65rem;">
        <div>
          <div style="font-size:.57rem;color:var(--muted);">σ Volatility</div>
          <div class="mono" style="font-size:1.45rem;font-weight:700;">{v:.4f}</div>
        </div>
        <span class="mono" style="font-size:.57rem;font-weight:700;padding:.22rem .5rem;
              border-radius:.5rem;background:rgba(255,255,255,.05);color:{rc};">{rlbl}</span>
      </div>
      <div class="rbars">{bars}</div>
    </div>""", unsafe_allow_html=True)

# ── Sparkline ─────────────────────────────────────────────────────────────────
def sparkline():
    data=st.session_state.spark; W,H=200,62
    mn,mx=min(data),max(data); rng=(mx-mn) or 1
    pts=" ".join(f"{(i/(len(data)-1))*W:.1f},{H-((v-mn)/rng)*H:.1f}" for i,v in enumerate(data))
    area=f"0,{H} {pts} {W},{H}"
    last=data[-1]; up=last>data[-2]
    stroke="hsl(145,100%,55%)" if up else "hsl(4,100%,65%)"
    col="var(--g)" if up else "var(--r)"
    st.markdown(f"""
    <div class="gc g" style="height:100%;display:flex;flex-direction:column;">
      <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:.5rem;">
        <div class="slbl" style="margin-bottom:0;"><span class="sdot" style="background:var(--g);"></span>Sentiment Volatility</div>
        <span class="mono" style="font-size:.8rem;font-weight:700;color:{col};
          text-shadow:0 0 12px {col}60;">{last:.1f}</span>
      </div>
      <svg viewBox="0 0 {W} {H}" preserveAspectRatio="none" style="flex:1;width:100%;">
        <defs>
          <linearGradient id="sg" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="{stroke}" stop-opacity=".25"/>
            <stop offset="100%" stop-color="{stroke}" stop-opacity="0"/>
          </linearGradient>
          <filter id="glow2"><feGaussianBlur stdDeviation="1.5" result="b"/>
            <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
        </defs>
        <polygon points="{area}" fill="url(#sg)"/>
        <polyline points="{pts}" fill="none" stroke="{stroke}" stroke-width="1.8"
                  stroke-linecap="round" stroke-linejoin="round" filter="url(#glow2)"/>
      </svg>
    </div>""", unsafe_allow_html=True)

# ── Quick Stats ───────────────────────────────────────────────────────────────
def quick_stats():
    st.markdown("""
    <div class="gc" style="height:100%;display:flex;align-items:center;">
      <div class="qs" style="width:100%;">
        <div><div class="qslbl">Win Rate</div><div class="qsval tg">68.4%</div></div>
        <div><div class="qslbl">Sharpe Ratio</div><div class="qsval tb">1.87</div></div>
        <div><div class="qslbl">Trades Today</div><div class="qsval">14</div></div>
        <div><div class="qslbl">Max Drawdown</div><div class="qsval tr">-3.2%</div></div>
      </div>
    </div>""", unsafe_allow_html=True)

# ── Portfolio Ledger ──────────────────────────────────────────────────────────
class Position(TypedDict):
    ticker:str; side:str; qty:int; entry:float; current:float; pnl:float
class Trade(TypedDict):
    ticker:str; side:str; entry:float; exit:float; pnl:float

_POS:list[Position]=[
    {"ticker":"NVDA","side":"LONG","qty":15,"entry":875.20,"current":912.45,"pnl":558.75},
    {"ticker":"AAPL","side":"LONG","qty":25,"entry":198.50,"current":201.30,"pnl":70.00},
    {"ticker":"TSLA","side":"SHORT","qty":8,"entry":245.80,"current":252.10,"pnl":-50.40},
    {"ticker":"META","side":"LONG","qty":12,"entry":515.60,"current":522.15,"pnl":78.60},
    {"ticker":"SPY","side":"LONG","qty":20,"entry":523.40,"current":525.80,"pnl":48.00},
]
_TRD:list[Trade]=[
    {"ticker":"GOOGL","side":"LONG","entry":175.20,"exit":179.85,"pnl":46.50},
    {"ticker":"AMZN","side":"SHORT","entry":185.90,"exit":182.30,"pnl":18.00},
    {"ticker":"MSFT","side":"LONG","entry":425.60,"exit":428.90,"pnl":59.40},
]

def _badge(side:str)->str:
    c="var(--g)" if side=="LONG" else "var(--r)"
    bg="rgba(0,255,127,.1)" if side=="LONG" else "rgba(255,60,60,.1)"
    return f'<span class="bdg" style="color:{c};background:{bg};">{side}</span>'

def ledger():
    pr=""
    for p in _POS:
        s="+" if p["pnl"]>=0 else ""; c="var(--g)" if p["pnl"]>=0 else "var(--r)"
        pr+=f"""<tr>
          <td style="font-weight:700;">{p['ticker']}</td><td>{_badge(p['side'])}</td>
          <td class="r">{p['qty']}</td>
          <td class="r tm">${p['entry']:.2f}</td><td class="r">${p['current']:.2f}</td>
          <td class="r" style="color:{c};font-weight:600;">{s}${p['pnl']:.2f}</td></tr>"""
    tr=""
    for t in _TRD:
        s="+" if t["pnl"]>=0 else ""; c="var(--g)" if t["pnl"]>=0 else "var(--r)"
        tr+=f"""<tr>
          <td style="font-weight:700;">{t['ticker']}</td><td>{_badge(t['side'])}</td>
          <td class="r tm">${t['entry']:.2f}</td><td class="r">${t['exit']:.2f}</td>
          <td class="r" style="color:{c};font-weight:600;">{s}${t['pnl']:.2f}</td></tr>"""
    st.markdown(f"""
    <div style="display:flex;flex-direction:column;gap:.85rem;">
      <div class="gc"><div class="slbl"><span class="sdot" style="background:var(--b);"></span>Active Positions</div>
        <div style="overflow-x:auto;">
          <table class="ldg"><thead><tr>
            <th>Ticker</th><th>Side</th><th class="r">Qty</th>
            <th class="r">Entry</th><th class="r">Current</th><th class="r">P&amp;L</th>
          </tr></thead><tbody>{pr}</tbody></table>
        </div>
      </div>
      <div class="gc"><div class="slbl"><span class="sdot" style="background:var(--pk);"></span>Trade History</div>
        <div style="overflow-x:auto;">
          <table class="ldg"><thead><tr>
            <th>Ticker</th><th>Side</th>
            <th class="r">Entry</th><th class="r">Exit</th><th class="r">Realized</th>
          </tr></thead><tbody>{tr}</tbody></table>
        </div>
      </div>
    </div>""", unsafe_allow_html=True)

# ── Oracle Stream ─────────────────────────────────────────────────────────────
_CC={"INGEST":"cI","BRAIN":"cB","RISK":"cR","DECISION":"cD"}
_CI={"INGEST":"🗄","BRAIN":"🧠","RISK":"🛡","DECISION":"🎯"}

def oracle():
    logs=st.session_state.logs; last=logs[-1] if logs else None
    pulse=""
    if last and last["cat"]=="DECISION":
        if "BUY" in last["msg"]: pulse="buy"
        elif "SELL" in last["msg"]: pulse="sell"
    html=""
    for lg in reversed(logs):
        cc=_CC.get(lg["cat"],"cI"); ic=_CI.get(lg["cat"],"•")
        mc="mBuy" if lg["cat"]=="DECISION" and "BUY" in lg["msg"] else \
           ("mSell" if lg["cat"]=="DECISION" and "SELL" in lg["msg"] else f"lmsg {cc}")
        html+=f"""<div class="lr">
          <span class="lts">{lg['ts']}</span>
          <span class="lcat {cc}">{ic}[{lg['cat']}]</span>
          <span class="{mc}">{lg['msg']}</span>
        </div>"""
    lat=12+random.random()*9
    st.markdown(f"""
    <div class="oracle {pulse}">
      <div class="oh">
        <div class="otitle"><span>⚙</span>AI Reasoning Stream</div>
        <div class="livebadge"><span class="dot"></span>LIVE</div>
      </div>
      <div class="obody">{html}</div>
      <div class="ofooter">
        <span>{len(logs)} events</span>
        <span>⚡ {lat:.0f}ms</span>
      </div>
    </div>""", unsafe_allow_html=True)

# ── Layout ────────────────────────────────────────────────────────────────────
navbar()
pulse_bar()

main, right = st.columns([3, 1], gap="medium")

with main:
    st.markdown('<div style="padding:.85rem .85rem 0;">', unsafe_allow_html=True)
    c1, c2 = st.columns([3, 2], gap="medium")
    with c1: feed()
    with c2: gauge()
    st.markdown("<div style='height:.7rem;'></div>", unsafe_allow_html=True)
    c3, c4, c5 = st.columns([1, 1, 1], gap="medium")
    with c3: decision()
    with c4:
        wallet()
        st.markdown("<div style='height:.55rem;'></div>", unsafe_allow_html=True)
        risk()
    with c5:
        sparkline()
        st.markdown("<div style='height:.55rem;'></div>", unsafe_allow_html=True)
        quick_stats()
    st.markdown("<div style='height:.7rem;'></div>", unsafe_allow_html=True)
    ledger()
    st.markdown("</div>", unsafe_allow_html=True)

with right:
    st.markdown('<div style="padding:.85rem .85rem 0 0;">', unsafe_allow_html=True)
    oracle()
    st.markdown("</div>", unsafe_allow_html=True)

# ── Auto-rerun ────────────────────────────────────────────────────────────────
time.sleep(2.4)
st.rerun()
