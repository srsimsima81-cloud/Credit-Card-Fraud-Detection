import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import joblib
import time
import os

# =====================================================
# PAGE CONFIG
# =====================================================
st.set_page_config(
    page_title="🛡️Fraud Shield AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# INTRO SCREEN 
# =====================================================

if "intro_done" not in st.session_state:

    import time  # ensure safe use

    intro = st.empty()

    intro.markdown("""
    <style>

    /* FULLSCREEN INTRO */
    .intro-wrap{
    height:100vh;
    display:flex;
    justify-content:center;
    align-items:center;
    flex-direction:column;
    background:radial-gradient(circle at center,#07111f 0%,#02040a 70%);
    overflow:hidden;
    position:relative;
    }

    /* FLOATING BLUE PARTICLES */
    .particle{
    position:absolute;
    border-radius:50%;
    background:#00f0ff;
    opacity:0.25;
    filter:blur(4px);
    animation:floatUp linear infinite;
    }

    .p1{width:8px;height:8px;left:12%;bottom:-20px;animation-duration:9s;}
    .p2{width:14px;height:14px;left:25%;bottom:-30px;animation-duration:12s;}
    .p3{width:10px;height:10px;left:48%;bottom:-20px;animation-duration:10s;}
    .p4{width:16px;height:16px;left:72%;bottom:-25px;animation-duration:13s;}
    .p5{width:9px;height:9px;left:88%;bottom:-20px;animation-duration:11s;}

    /* WARNING PARTICLES */
    .warn-particle{
    position:absolute;
    font-size:18px;
    color:#ff003c;
    text-shadow:0 0 10px #ff003c,0 0 20px #ff003c;
    opacity:0.9;
    z-index:1;
    animation:floatWarn linear infinite;
    }

    .w1{left:15%;bottom:-50px;animation-duration:12s;}
    .w2{left:30%;bottom:-80px;animation-duration:14s;}
    .w3{left:50%;bottom:-40px;animation-duration:10s;}
    .w4{left:70%;bottom:-90px;animation-duration:16s;}
    .w5{left:85%;bottom:-60px;animation-duration:13s;}

    /* TITLE */
    .intro-title{
    font-size:62px;
    font-weight:900;
    color:white;
    letter-spacing:1px;
    text-shadow:0 0 12px #00f0ff,0 0 24px #00f0ff,0 0 42px #ff00ea;
    margin-top:22px;
    margin-bottom:10px;
    animation:titleIn 1.4s ease-out forwards;
    }

    /* SUBTITLE */
    .intro-sub{
    font-size:18px;
    color:#dbeafe;
    margin-bottom:26px;
    animation:titleIn 1.8s ease-out forwards;
    }

    /* SHIELD */
    .shield-box{
    position:relative;
    width:220px;
    height:220px;
    display:flex;
    justify-content:center;
    align-items:center;
    border-radius:50%;
    background:rgba(255,255,255,0.03);
    box-shadow:0 0 18px rgba(0,240,255,0.25),
                0 0 60px rgba(0,240,255,0.10),
                inset 0 0 22px rgba(255,255,255,0.05);
    animation:popIn 1.2s ease-out forwards;
    }

    .real-shield{
    font-size:130px;
    filter:drop-shadow(0 0 12px #00f0ff) drop-shadow(0 0 28px #00f0ff);
    animation:glowFlash 1.5s ease-in-out;
    }

    /* SCAN */
    .scan-line{
    position:absolute;
    left:25px;
    right:25px;
    height:6px;
    top:28px;
    border-radius:20px;
    background:linear-gradient(90deg,transparent,#ff003c,#ff7a95,#ff003c,transparent);
    box-shadow:0 0 10px #ff003c,0 0 24px #ff003c;
    animation:scanMove 2.2s ease-in-out infinite;
    }

    /* WARNING TEXT */
    .warn{
    margin-top:24px;
    font-size:16px;
    font-weight:900;
    color:#ff4d6d;
    text-shadow:0 0 10px #ff003c;
    animation:blink 1s infinite;
    }

    /* LOADER */
    .load{
    margin-top:20px;
    width:360px;
    height:10px;
    border-radius:20px;
    background:rgba(255,255,255,0.06);
    overflow:hidden;
    }

    .fill{
    height:100%;
    width:0%;
    background:linear-gradient(90deg,#00f0ff,#7c3aed,#ff00ea);
    box-shadow:0 0 18px #00f0ff;
    animation:loadBar 3s linear forwards;
    }

    /* ANIMATIONS */
    @keyframes floatUp{
    0%{transform:translateY(0) scale(0.6);opacity:0;}
    20%{opacity:0.6;}
    100%{transform:translateY(-120vh) scale(1.2);opacity:0;}
    }

    @keyframes floatWarn{
    0%{transform:translateY(0) scale(0.8);opacity:0;}
    10%{opacity:0.9;}
    100%{transform:translateY(-120vh) scale(1.2);opacity:0;}
    }

    @keyframes popIn{
    0%{transform:scale(0.3);opacity:0;}
    70%{transform:scale(1.15);opacity:1;}
    100%{transform:scale(1);}
    }

    @keyframes titleIn{
    0%{opacity:0;transform:translateY(20px);}
    100%{opacity:1;transform:translateY(0);}
    }

    @keyframes glowFlash{
    0%{opacity:0;}
    50%{opacity:1;}
    100%{opacity:1;}
    }

    @keyframes scanMove{
    0%{top:28px;}
    50%{top:186px;}
    100%{top:28px;}
    }

    @keyframes blink{
    0%{opacity:0.35;}
    50%{opacity:1;}
    100%{opacity:0.35;}
    }

    @keyframes loadBar{
    0%{width:0%;}
    100%{width:100%;}
    }

    </style>

    <div class="intro-wrap">

    <div class="particle p1"></div>
    <div class="particle p2"></div>
    <div class="particle p3"></div>
    <div class="particle p4"></div>
    <div class="particle p5"></div>

    <div class="warn-particle w1">❗</div>
    <div class="warn-particle w2">⚠</div>
    <div class="warn-particle w3">❗</div>
    <div class="warn-particle w4">⚠</div>
    <div class="warn-particle w5">❗</div>

    <div class="shield-box">
    <div class="real-shield">🛡️</div>
    <div class="scan-line"></div>
    </div>

    <div class="intro-title">FRAUD SHIELD AI</div>

    <div class="intro-sub">Initializing Neural Security Engine</div>

    <div class="warn">⚠ Deep Threat Scan In Progress...</div>

    <div class="load"><div class="fill"></div></div>

    </div>
    """, unsafe_allow_html=True)

    time.sleep(6.5)
    intro.empty()

    st.session_state.intro_done = True

# =====================================================
# LOAD DATA
# =====================================================
df = pd.read_csv("data/creditcard_sample.csv")

model = joblib.load("models/fraud_model.pkl")
scaler = joblib.load("models/scaler.pkl")

# =====================================================
# METRICS
# =====================================================
X = df.drop("Class", axis=1)
X_scaled = scaler.transform(X)

pred = model.predict(X_scaled)
prob = model.predict_proba(X_scaled)[:, 1]

df["Prediction"] = pred
df["RiskScore"] = prob * 100

total_tx = len(df)
frauds = int(df["Prediction"].sum())
safe = total_tx - frauds
safe_rate = round((safe / total_tx) * 100, 2)
avg_risk = round(df["RiskScore"].mean(), 2)

# =====================================================
# MAIN CSS
# =====================================================
st.markdown("""
<style>

html, body, [class*="css"]{
font-family:Segoe UI;
}

.stApp{
background:#02040a;
color:white;
}

section[data-testid="stSidebar"]{
background:rgba(0,0,0,0.55);
border-right:1px solid #00f0ff33;
}

.hero{
padding:28px;
border-radius:24px;
background:rgba(255,255,255,0.03);
border:1px solid #00f0ff44;
box-shadow:0 0 18px #00f0ff44,0 0 30px #ff00ea22;
margin-bottom:25px;
}

.hero-title{
font-size:36px;
font-weight:900;
color:white;
white-space:nowrap;
text-shadow:0 0 10px #00f0ff,0 0 20px #00f0ff;
}

.hero-sub{
font-size:15px;
color:#dbeafe;
margin-top:8px;
white-space:nowrap;
letter-spacing:0.5px;
}

.card{
background:rgba(255,255,255,0.03);
border-radius:20px;
padding:22px;
border:1px solid #00f0ff33;
box-shadow:0 0 12px #00f0ff22;
margin-bottom:18px;
}

.label{
font-size:14px;
color:#cbd5e1;
}

.metric{
font-size:34px;
font-weight:900;
color:white;
text-shadow:0 0 10px #00f0ff;
}

.ticker-wrap{
overflow:hidden;
white-space:nowrap;
border:1px solid #00f0ff33;
border-radius:14px;
padding:10px;
margin-bottom:18px;
background:rgba(255,255,255,0.03);
}

.ticker{
display:inline-block;
padding-left:100%;
animation:tickerMove 18s linear infinite;
font-weight:700;
color:#00f0ff;
}

@keyframes tickerMove{
0%{transform:translateX(0);}
100%{transform:translateX(-100%);}
}

.radar-wrap{
display:flex;
justify-content:space-between;
align-items:center;
gap:30px;
}

.hero-left{
width:55%;
}

.radar-box{
width:320px;
height:320px;
position:relative;
border-radius:50%;
border:2px solid rgba(0,255,255,0.35);
box-shadow:0 0 14px #00f0ff,inset 0 0 20px #00f0ff33;
overflow:hidden;
}

.ring1,.ring2,.ring3{
position:absolute;
border-radius:50%;
border:1px solid rgba(0,255,255,0.25);
top:50%;
left:50%;
transform:translate(-50%,-50%);
}

.ring1{width:90px;height:90px;}
.ring2{width:180px;height:180px;}
.ring3{width:270px;height:270px;}

.sweep{
position:absolute;
width:160px;
height:4px;
background:linear-gradient(90deg,#00f0ff,transparent);
top:50%;
left:50%;
transform-origin:left center;
animation:spin 2s linear infinite;
box-shadow:0 0 18px #00f0ff;
}

.center-dot{
position:absolute;
width:14px;
height:14px;
background:#00f0ff;
border-radius:50%;
top:50%;
left:50%;
transform:translate(-50%,-50%);
box-shadow:0 0 18px #00f0ff;
}

.dot{
position:absolute;
width:10px;
height:10px;
border-radius:50%;
background:#ff004c;
box-shadow:0 0 16px #ff004c;
animation:blink 1.3s infinite;
}

.d1{top:70px;left:220px;}
.d2{top:210px;left:90px;}
.d3{top:140px;left:250px;}

.scan-status{
position:absolute;
bottom:15px;
width:100%;
text-align:center;
font-size:13px;
color:#00f0ff;
font-weight:700;
}

@keyframes spin{
from{transform:rotate(0deg);}
to{transform:rotate(360deg);}
}

@keyframes blink{
0%{opacity:0.2;}
50%{opacity:1;}
100%{opacity:0.2;}
}

.danger-card{
background:rgba(255,0,0,0.05);
border:1px solid #ff003c;
border-radius:24px;
padding:22px;
box-shadow:0 0 14px #ff003c,0 0 28px rgba(255,0,60,0.35);
}

.danger-title{
font-size:20px;
font-weight:900;
color:#ff4d6d;
margin-bottom:18px;
display:flex;
align-items:center;
gap:10px;
}

.warn-icon{
width:0;
height:0;
border-left:12px solid transparent;
border-right:12px solid transparent;
border-bottom:22px solid #ff003c;
position:relative;
}

.warn-icon::after{
content:'!';
position:absolute;
top:6px;
left:-3px;
font-size:12px;
font-weight:900;
color:white;
}

.danger-row{
padding:12px;
margin-bottom:10px;
border-radius:14px;
background:rgba(255,255,255,0.02);
border-left:4px solid #ff003c;
color:#ffe6ea;
font-weight:600;
}

.stButton>button{
width:100%;
border:none;
border-radius:14px;
padding:12px;
font-weight:800;
color:white;
background:linear-gradient(90deg,#00eaff,#7c3aed,#ff00ea);
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# SIDEBAR
# =====================================================
st.sidebar.title("🛡️ Fraud Shield AI")
page = st.sidebar.radio("Navigation",
["Dashboard", "Live Scanner", "Analytics"])

# =====================================================
# TICKER
# =====================================================
st.markdown(f"""
<div class="ticker-wrap">
<div class="ticker">
🛡 Dataset Loaded: {total_tx} Records &nbsp;&nbsp;&nbsp;
⚠ Frauds Found: {frauds} &nbsp;&nbsp;&nbsp;
✅ Safe Transactions: {safe} &nbsp;&nbsp;&nbsp;
📊 Avg Risk Score: {avg_risk}% &nbsp;&nbsp;&nbsp;
</div>
</div>
""", unsafe_allow_html=True)

# =====================================================
# HERO
# =====================================================
st.markdown("""
<div class="hero">
<div class="radar-wrap">

<div class="hero-left">
<div class="hero-title">🛡️ FRAUD SHIELD AI</div>
<div class="hero-sub">
Live Cyber Monitoring • AI Fraud Intelligence • Neon Threat Scanner
</div>
</div>

<div class="radar-box">
<div class="ring1"></div>
<div class="ring2"></div>
<div class="ring3"></div>
<div class="sweep"></div>
<div class="center-dot"></div>
<div class="dot d1"></div>
<div class="dot d2"></div>
<div class="dot d3"></div>
<div class="scan-status">LIVE FRAUD MONITORING</div>
</div>

</div>
</div>
""", unsafe_allow_html=True)

# =====================================================
# PAGES
# =====================================================
if page == "Dashboard":

    c1, c2, c3, c4 = st.columns(4)

    cards = [
        ("Transactions", total_tx),
        ("Frauds Detected", frauds),
        ("Safe Rate", f"{safe_rate}%"),
        ("Avg Risk", f"{avg_risk}%")
    ]

    for col, item in zip([c1, c2, c3, c4], cards):
        with col:
            st.markdown(f"""
            <div class="card">
                <div class="label">{item[0]}</div>
                <div class="metric">{item[1]}</div>
            </div>
            """, unsafe_allow_html=True)

    left, right = st.columns([2,1])

    with left:
        fraud_counts = df.groupby("Transaction_Count_24H")["Prediction"].sum().reset_index()

        fig = px.line(
            fraud_counts,
            x="Transaction_Count_24H",
            y="Prediction",
            markers=True
        )

        fig.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font_color='white'
        )

        st.plotly_chart(fig, use_container_width=True)

    with right:
        top_risk = df.sort_values("RiskScore", ascending=False).head(5)

        st.markdown("""
        <div class="danger-card">
        <div class="danger-title">
        <div class="warn-icon"></div>
        LIVE RISK FEED
        </div>
        """, unsafe_allow_html=True)

        for _, row in top_risk.iterrows():
            st.markdown(f"""
            <div class="danger-row">
            ₹{row['Amount']:.0f} • Risk {row['RiskScore']:.1f}%
            </div>
            """, unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)


elif page == "Live Scanner":

    st.subheader("🛡 Live Transaction Scanner")

    col1, col2 = st.columns(2)

    with col1:
        amount = st.number_input("Amount", 0.0, 1000000.0, 5000.0)
        t = st.number_input("Time", 0, 86400, 30000)
        loc = st.selectbox("Location Risk", [0,1])

    with col2:
        mer = st.selectbox("Merchant Risk", [0,1])
        tx = st.number_input("Transactions in 24H", 1,100,2)

    if st.button("Scan Transaction"):

        arr = np.array([[amount,t,loc,mer,tx]])
        arr = scaler.transform(arr)

        pred = model.predict(arr)[0]
        risk = model.predict_proba(arr)[0][1]*100

        if pred == 1:
            st.error(f"⚠ Fraud Detected • Risk {risk:.2f}%")
        else:
            st.success(f"✅ Safe Transaction • Risk {risk:.2f}%")


else:

    pie = px.pie(
        names=["Safe","Fraud"],
        values=[safe,frauds],
        hole=0.7
    )

    pie.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        font_color='white'
    )

    st.plotly_chart(pie, use_container_width=True)

    hist = px.histogram(df, x="Amount", nbins=30)

    hist.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font_color='white'
    )

    st.plotly_chart(hist, use_container_width=True)