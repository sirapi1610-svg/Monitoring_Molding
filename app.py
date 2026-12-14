# ============================================================
# Moldshop (Tooling) Monitoring - Versi Web Streamlit
# Tema: Blue Metallic No.3 + Logo KP
# Data: Open Issue Project No.1-30 + Per Supplier + Repair + MOM
# Cara jalan: streamlit run app.py
# ============================================================

import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date
import io

st.set_page_config(page_title="Moldshop (Tooling) Monitoring", layout="wide", page_icon="🔧")

# ---------------- TEMA BLUE METALLIC NO.3 ----------------
st.markdown("""
<style>
    .stApp { background: linear-gradient(135deg, #0F2A44 0%, #1A4A7A 45%, #2E86C1 100%); }
    .main-card { background: rgba(255,255,255,0.97); border-radius: 16px; padding: 20px; box-shadow: 0 8px 24px rgba(0,0,0,0.25); margin-bottom: 16px; }
    .header-box { background: white; border-radius: 16px; padding: 18px 24px; display:flex; justify-content:space-between; align-items:center; border-bottom: 5px solid transparent; border-image: linear-gradient(to right, #E74C3C, #2E86C1) 1; }
    .kpi-box { background: white; border-radius: 14px; padding: 16px; text-align:center; box-shadow: 0 4px 12px rgba(0,0,0,0.15); }
    .kpi-num { font-size: 30px; font-weight: 800; color: #0F2A44; }
    .kpi-label { font-size: 12px; color: #7F8C8D; font-weight: 700; letter-spacing: 0.5px; }
    .badge-close { background:#2ECC71; color:white; padding:4px 10px; border-radius:20px; font-size:12px; font-weight:700; }
    .badge-open { background:#E74C3C; color:white; padding:4px 10px; border-radius:20px; font-size:12px; font-weight:700; }
    .badge-wait { background:#F1C40F; color:#0F2A44; padding:4px 10px; border-radius:20px; font-size:12px; font-weight:700; }
    .section-title { font-size: 20px; font-weight: 800; color: #0F2A44; margin-bottom: 8px; }
    div[data-testid="stSidebar"] { background: white; }
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER + LOGO KP ----------------
st.markdown("""
<div class="header-box">
    <div style="display:flex; align-items:center; gap:14px;">
        <div style="background:#E74C3C; width:58px; height:58px; border-radius:12px; display:flex; align-items:center; justify-content:center;">
            <span style="color:#FFD700; font-size:28px; font-weight:900; font-style:italic;">KP</span>
        </div>
        <div>
            <div style="font-size:28px; font-weight:900; color:#0F2A44; line-height:1;">Moldshop</div>
            <div style="font-size:16px; color:#0F2A44;">( Tooling ) Summary</div>
        </div>
    </div>
    <div style="text-align:right;">
        <div style="color:#95A5A6; font-size:14px;">Weekly Sync</div>
        <div style="font-weight:700; color:#0F2A44;">W2 Desember 2026</div>
    </div>
</div>
""", unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

# ---------------- DATA DEFAULT (Sesuai PPT No.1-30) ----------------
@st.cache_data
def load_default():
    data = [
        # No, Part Name, Part No, Proses, Aset, Customer, LOI, Maker, Target, Aktual, Keterangan, Status, Repair, Delay
        [1,"TUBE","T0323209","INJECTION PLASTIC","ASTL06MO0199","PT DIAMOND","2026-02-04","ARTOP","2026-05-20","2026-06-26","ON SCHEDULE RE TRIAL AFTER REPAIR","CLOSE MFG",3,0],
        [2,"RAIN COVER","T0373066","INJECTION RUBBER","ASTL05MO0570","PT DIAMOND","2026-02-04","JRPI","2026-05-20","2026-06-20","ON PROSES REPAIR DAN RE SCHEDULE TRIAL","CLOSE MFG",3,30],
        [3,"PLUG BOOTS","T0373067","INJECTION RUBBER","ASTL05MO0571","PT DIAMOND","2026-02-10","JRPI","2026-05-15","2026-06-20","ON PROSES TRIAL","CLOSE MFG",2,45],
        [4,"PROTECTOR DA/BD BASE","7179-0637-30","INJECTION PLASTIC","ASTL06MO0202","PASI","2026-04-22","PT KNT","2026-12-18","","Trial In Maker - ON PROSES MFG","OPEN",0,0],
        [5,"PROTECTOR L SIDE BASE","7179-0641-30","INJECTION PLASTIC","ASTL06MO0203","PASI","2026-04-22","PT KNT","2026-12-17","","Trial In Maker - ON PROSES MFG","OPEN",0,0],
        [6,"PROTECTOR R SIDE BASE","7279-0639-3W","INJECTION PLASTIC","ASTL06MO0204","PASI","2026-04-22","ARTOP","2026-12-19","","Trial In Maker - ON PROSES MFG","OPEN",0,0],
        [7,"PROTECTOR R SIDE COVER","7179-0640-30","INJECTION PLASTIC","ASTL06MO0205","PASI","2026-04-22","ARTOP","2026-12-19","","Trial In Maker - ON PROSES MFG","OPEN",0,0],
        [8,"PROTECTOR DA/BD COVER","X32584-2102","INJECTION PLASTIC","ASTL06MO0206","PASI","2026-04-22","PT KNT","2026-12-19","","Trial In Maker - ON PROSES MFG","OPEN",0,0],
        [9,"GROMMET 24.2","7075-2548-30","INJECTION RUBBER","ASTL05MO0576","PASI","2026-04-22","JRPI","2026-12-18","","ON PROSES MACHINING 44%","OPEN",0,0],
        [10,"GROMMET 19.6","7075-2574-30","INJECTION RUBBER","ASTL05MO0577","PASI","2026-04-22","CHONGQING","2026-12-15","","ON PROSES MACHINING 51%","OPEN",0,0],
        [11,"O-RING 11.8-5.8","XXXXXXXXXX","INJECTION RUBBER CRB","ASTL05MB0019","PT ISE","2026-07-21","NINGBO LARRY","2026-09-25","","MENUNGGU APPROVAL SAMPLE","OPEN",0,0],
        [12,"FAN ASSY","3301-103-5110-A","INJECTION PLASTIC","ASTL06MO0207","PT T.RAD","2026-07-29","PT KNT","2026-09-20","2026-10-16","DELIVERY TO MAJALENGKA - SCHEDULE RE TRIAL","CLOSE MFG",4,0],
        [13,"SHROUD COMP","3631-511-5500","INJECTION PLASTIC","ASTL06MO0208","PT T.RAD","2026-07-29","PT KNT","2026-09-20","2026-10-28","ON PROSES INSPECT BASE JIG","CLOSE MFG",3,0],
        [14,"CAP RUBBER","G04129-02","COMPRESSION RUBBER","ASTL04MO0732","PT TOYO DENSO","2026-04-08","JRPI","2026-10-08","","ON PROSES CEK & IRD","OPEN",0,0],
        [15,"DASH PRT LH BASE #2","7176-9922-30","INJECTION PLASTIC","ASTL06MO0209","PASI","2026-08-19","PT KNT","2026-10-15","","ON SCHEDULE TRIAL IDI","CLOSE MFG",0,0],
        [16,"CUSHION","56B-54-36960","INJECTION RUBBER","ASTL05MO0581","PT KOMATSU","2026-09-07","PT SEWIS","2026-11-10","2026-09-29","ON SCHEDULE TRIAL T0","CLOSE MFG",0,0],
        [17,"GROMMET","425-43-11180","COMPRESSION RUBBER","ASTL04MO0736","PT KOMATSU","2026-09-15","ME","2026-11-14","2026-10-23","ON SCHEDULE TRIAL T0","CLOSE MFG",0,0],
        [18,"RUBBER","56D-03-31980","INJECTION RUBBER","ASTL05MO0582","PT KOMATSU","2026-09-15","PT SEWIS","2026-11-13","2026-10-26","ON SCHEDULE TRIAL T0","CLOSE MFG",0,0],
        [19,"RUBBER","56B-03-31971","INJECTION RUBBER","ASTL05MO0583","PT KOMATSU","2026-09-15","PT SEWIS","2026-11-13","2026-10-26","ON SCHEDULE TRIAL T0","CLOSE MFG",0,0],
        [20,"RUBBER","T3MM AA-62-001","COMPRESSION RUBBER","ASTL04MO0737","PT KOMATSU","2026-09-24","PT SEWIS","2026-11-26","2026-10-13","PREPARE SAMPLE","CLOSE MFG",1,0],
        [21,"ELBOW","AA-02-005","INJECTION RUBBER","ASTL05MO0584","PT KOMATSU","2026-09-24","PT SEWIS","2026-11-26","2026-11-25","PROSES PREPARE SAMPLE - Core Scratch","CLOSE MFG",1,0],
        [22,"GASKET","96900-05667","INJECTION RUBBER","ASTL05MO0586","PT GS ELECTECH","2026-09-29","PT SEWIS","2026-11-29","2026-11-04","PROSES REPAIR PRODUK MISMATCH","CLOSE MFG",2,0],
        [23,"RUBBER COVER","430-1035-00","COMPRESSION RUBBER","ASTL04MO0738","PT MECOINDO","2026-10-12","PT SEWIS","2026-12-11","","PROSES MACHINING 53%","OPEN",0,0],
        [24,"BOOT GUIDE PIN #2","51-23311-55710-00","COMPRESSION RUBBER","ASTL04MO0739","PT AKEBONO","2026-10-13","ME","2026-12-13","2026-11-19","SAMPLE JUDGEMENT 80 PCS OK - IRD READY","CLOSE MFG",0,0],
        [25,"INSULATOR #3","ZHG006-701","COMPRESSION RUBBER","ASTL04MO0740","PT EWINDO","2026-10-21","ME","2026-10-18","","ON PROSES MACHINING 69%","OPEN",0,0],
        [26,"ABS PROTECTOR","X32684-2203","INJECTION PLASTIC","ASTL06MO0210","PT AUTOCOMP","2026-10-28","KNT","2026-12-23","","ON PROSES PARSIAL MACHINING","OPEN",0,0],
        [27,"W9013M/GSKT LENS #1","0995574700","INJECTION RUBBER","ASTL05MO0587","PT ISE","2026-11-05","SEWIS","2027-01-05","","PROSES MFG 51%","OPEN",0,0],
        [28,"W9013M/GSKT LENS #2","0995574700","INJECTION RUBBER","ASTL05MO0588","PT ISE","2026-11-05","SEWIS","2027-01-05","","PROSES MFG 53%","OPEN",0,0],
        [29,"O-RING","07000-B3032","INJECTION RUBBER CRB","","PT KMSI","2026-11-27","SEWIS","2027-02-09","","PARTIAL PO MATERIAL","OPEN",0,0],
        [30,"O-RING","07000-83038","INJECTION RUBBER CRB","","PT KMSI","2026-11-27","SEWIS","2027-02-09","","PARTIAL PO MATERIAL","OPEN",0,0],
    ]
    cols = ["NO","PART NAME","PART NO","PROSES","ASET TOOLS","CUSTOMER","TANGGAL LOI","MAKER","TARGET FINISH","AKTUAL FINISH","KETERANGAN","STATUS MFG","TOTAL REPAIR","DELAY"]
    return pd.DataFrame(data, columns=cols)

# ---------------- SIDEBAR ----------------
st.sidebar.markdown("### 🔧 Moldshop Menu")
menu = st.sidebar.radio("Pilih Halaman", ["📊 Dashboard", "📋 Open Issue Project", "🏭 Per Supplier", "🛠️ Repair & Hot Issue", "📅 MOM Weekly Sync", "➕ Tambah / Edit Data"])
st.sidebar.markdown("---")
uploaded = st.sidebar.file_uploader("📁 Upload Excel Monitoring (opsional)", type=["xlsx","xls"])
if uploaded:
    try:
        df = pd.read_excel(uploaded)
        # Normalisasi nama kolom
        df.columns = [c.strip().upper() for c in df.columns]
    except Exception as e:
        st.sidebar.error(f"Gagal baca Excel: {e}")
        df = load_default()
else:
    df = load_default()

# Bersihkan tanggal
for c in ["TANGGAL LOI","TARGET FINISH","AKTUAL FINISH"]:
    if c in df.columns:
        df[c] = pd.to_datetime(df[c], errors="coerce")
today = pd.Timestamp(date.today())

def hitung_status(row):
    s = str(row.get("STATUS MFG","")).upper()
    if "CLOSE" in s:
        return "CLOSE MFG"
    # Kalau OPEN tapi target sudah lewat -> OVERDUE
    if pd.notna(row.get("TARGET FINISH")) and row["TARGET FINISH"] < today:
        return "OVERDUE"
    return "OPEN"

if "STATUS MFG" in df.columns:
    df["STATUS_HITUNG"] = df.apply(hitung_status, axis=1)
else:
    df["STATUS_HITUNG"] = "OPEN"

# Filter global di sidebar
st.sidebar.markdown("### 🔍 Filter")
all_maker = sorted(df["MAKER"].dropna().unique()) if "MAKER" in df.columns else []
all_cust = sorted(df["CUSTOMER"].dropna().unique()) if "CUSTOMER" in df.columns else []
f_maker = st.sidebar.multiselect("Maker", all_maker, default=all_maker)
f_cust = st.sidebar.multiselect("Customer", all_cust, default=all_cust)
f_status = st.sidebar.multiselect("Status", ["CLOSE MFG","OPEN","OVERDUE"], default=["CLOSE MFG","OPEN","OVERDUE"])
cari = st.sidebar.text_input("🔍 Cari Part Name / Part No", "")

df_f = df.copy()
if "MAKER" in df_f.columns: df_f = df_f[df_f["MAKER"].isin(f_maker)]
if "CUSTOMER" in df_f.columns: df_f = df_f[df_f["CUSTOMER"].isin(f_cust)]
df_f = df_f[df_f["STATUS_HITUNG"].isin(f_status)]
if cari:
    df_f = df_f[df_f["PART NAME"].astype(str).str.contains(cari, case=False, na=False) | df_f["PART NO"].astype(str).str.contains(cari, case=False, na=False)]

def badge(s):
    if s=="CLOSE MFG": return '<span class="badge-close">CLOSE MFG</span>'
    if s=="OVERDUE": return '<span class="badge-open">OVERDUE</span>'
    return '<span class="badge-wait">OPEN</span>'

def tampil_tabel(df_show):
    d = df_show.copy()
    d["STATUS"] = d["STATUS_HITUNG"].apply(badge)
    cols = ["NO","PART NAME","PART NO","PROSES","ASET TOOLS","CUSTOMER","MAKER","TARGET FINISH","AKTUAL FINISH","KETERANGAN","STATUS","TOTAL REPAIR","DELAY"]
    cols = [c for c in cols if c in d.columns]
    # Format tanggal jadi dd/mm/yyyy
    for c in ["TARGET FINISH","AKTUAL FINISH"]:
        if c in d.columns:
            d[c] = pd.to_datetime(d[c], errors="coerce").dt.strftime("%d/%m/%Y")
    st.write(d[cols].to_html(escape=False, index=False), unsafe_allow_html=True)

# ================= DASHBOARD =================
if menu == "📊 Dashboard":
    total = len(df_f)
    close_n = (df_f["STATUS_HITUNG"]=="CLOSE MFG").sum()
    open_n = (df_f["STATUS_HITUNG"]=="OPEN").sum()
    overdue_n = (df_f["STATUS_HITUNG"]=="OVERDUE").sum()
    pct = round(close_n/total*100,1) if total else 0

    k1,k2,k3,k4 = st.columns(4)
    for col, num, label, warna in [
        (k1, total, "TOTAL PROJECT", "#0F2A44"),
        (k2, f"{close_n} ({pct}%)", "CLOSE MFG", "#2ECC71"),
        (k3, open_n, "OPEN", "#F1C40F"),
        (k4, overdue_n, "OVERDUE", "#E74C3C"),
    ]:
        with col:
            st.markdown(f'<div class="kpi-box"><div class="kpi-num" style="color:{warna}">{num}</div><div class="kpi-label">{label}</div></div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    g1,g2 = st.columns(2)
    with g1:
        st.markdown('<div class="main-card"><div class="section-title">📊 Status Project</div>', unsafe_allow_html=True)
        fig = px.pie(df_f, names="STATUS_HITUNG", color="STATUS_HITUNG",
                     color_discrete_map={"CLOSE MFG":"#2ECC71","OPEN":"#F1C40F","OVERDUE":"#E74C3C"}, hole=0.45)
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    with g2:
        st.markdown('<div class="main-card"><div class="section-title">🏭 Per Maker (Stacked)</div>', unsafe_allow_html=True)
        if "MAKER" in df_f.columns:
            pm = df_f.groupby("MAKER")["STATUS_HITUNG"].value_counts().unstack(fill_value=0)
            fig2 = px.bar(pm, barmode="stack", color_discrete_map={"CLOSE MFG":"#2ECC71","OPEN":"#F1C40F","OVERDUE":"#E74C3C"})
            st.plotly_chart(fig2, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="main-card"><div class="section-title">🔍 Breakdown Otomatis</div>', unsafe_allow_html=True)
    c1,c2 = st.columns(2)
    with c1:
        st.success(f"**CLOSE MFG: {close_n} item**")
        st.dataframe(df_f[df_f["STATUS_HITUNG"]=="CLOSE MFG"][["PART NAME","PART NO","CUSTOMER","DELAY"]], use_container_width=True)
    with c2:
        st.error(f"**OPEN + OVERDUE: {open_n+overdue_n} item - Fokus Follow-up**")
        st.dataframe(df_f[df_f["STATUS_HITUNG"]!="CLOSE MFG"][["PART NAME","PART NO","MAKER","TARGET FINISH","KETERANGAN"]], use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ================= OPEN ISSUE =================
elif menu == "📋 Open Issue Project":
    st.markdown('<div class="main-card"><div class="section-title">📋 1. Open Issue Project - Detail No.1-30</div>', unsafe_allow_html=True)
    tampil_tabel(df_f)
    st.markdown('</div>', unsafe_allow_html=True)
    # Breakdown 3 kelompok
    st.markdown('<div class="main-card"><div class="section-title">📦 Breakdown per Kelompok</div>', unsafe_allow_html=True)
    t1,t2,t3 = st.tabs(["No.1-10 DIAMOND & PASI", "No.11-20 T.RAD / KOMATSU / ISE", "No.21-30 KOMATSU / ISE / KMSI"])
    with t1:
        st.write("**3 CLOSE (DIAMOND)** vs **7 OPEN (PASI)** - Fokus: Trial In Maker PASI, target 15-19 Des 2026, Grommet machining 44% & 51%.")
        tampil_tabel(df_f[df_f["NO"].between(1,10)])
    with t2:
        st.write("**8 CLOSE** vs **2 OPEN** - Komatsu & T.RAD sudah tuntas. Fokus: O-Ring ISE menunggu approval sample, Cap Rubber Toyo Denso cek & IRD.")
        tampil_tabel(df_f[df_f["NO"].between(11,20)])
    with t3:
        st.write("**3 CLOSE** vs **7 OPEN** - Fokus Januari: Lens ISE 51% & 53%, Februari: O-Ring KMSI Partial PO Material.")
        tampil_tabel(df_f[df_f["NO"].between(21,30)])
    st.markdown('</div>', unsafe_allow_html=True)

# ================= PER SUPPLIER =================
elif menu == "🏭 Per Supplier":
    st.markdown('<div class="main-card"><div class="section-title">🏭 Per Supplier - Progress MFG</div>', unsafe_allow_html=True)
    # Data progress dari PDF kamu
    progress = pd.DataFrame([
        ["SEWIS","Cushion / Rubber / Elbow / Gasket",100],["SEWIS","Rubber Cover",13],["SEWIS","W9013M Lens 1 & 2",15],
        ["CV ME","Grommet / Cap Cord / Boot Guide Pin",100],["CV ME","Insulator",18],
        ["DPT","Dash PRT Cover & Base",100],["DPT","Protector (Cancel - Waiting 3D)",13],
        ["KNT","Fan Assy & Shroud",100],["KNT","Protector",23],["KNT","ABS Protector",10],
        ["JRPI","Grommet / Rain Cover / Plug Boots / Boot FR",100],["JRPI","Grommet X32535",10],["JRPI","Cap Rubber",46],
        ["NINGBO LARRY","14 item O-Ring / Gasket / Seal",100],["NINGBO LARRY","O-Ring 11.8-5.8",38],
        ["ARTOP","Clip / UN Floor Protector / Rubber Throt",100],["ARTOP","FR Door Grommet",68],["ARTOP","Tube",62],["ARTOP","Protector Yazaki (Waiting 3D)",10],
        ["CHONGQING","Gasket Chamber",100],["CHONGQING","Grommet",17],
    ], columns=["SUPPLIER","ITEM","PROGRESS %"])
    fig = px.bar(progress, x="PROGRESS %", y="SUPPLIER", color="PROGRESS %", orientation="h", color_continuous_scale=["#E74C3C","#F1C40F","#2ECC71"])
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(progress, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('<div class="main-card"><div class="section-title">📋 Tabel per Supplier (dari filter)</div>', unsafe_allow_html=True)
    tampil_tabel(df_f)
    st.markdown('</div>', unsafe_allow_html=True)

# ================= REPAIR =================
elif menu == "🛠️ Repair & Hot Issue":
    st.markdown('<div class="main-card"><div class="section-title">🛠️ Repair & Hot Issue - PT SEWIS</div>', unsafe_allow_html=True)
    repair = pd.DataFrame([
        ["GROMMET HEATER HARNESS","G06346","TOYO DENSO","Wait Inspect Report","OPEN"],
        ["COVER FUEL FILLER CAP","89261-52S00","SUZUKI","OK By IRD KPS","CLOSE"],
        ["GROMMET 3P RELEASE","G06385","TOYO DENSO","OK By IRD KPS","CLOSE"],
        ["CONICAL RUBBER BONDED","TB1014-06.0-001","INKA","Wait Re Trial","OPEN"],
        ["GRIP R HANDLE RELEASE","G06387","TOYO DENSO","OK Etching","CLOSE"],
        ["BOOT FR BRK CABLE CAP","45451-KEY-7002-H1","DCCI","NG - Dimensi Over","OPEN"],
        ["RC19006 STAY #2","B6569-459-00","MAPI","On Schedule Trial","CLOSE"],
        ["CUSHION / RUBBER KOMATSU","56B-50-12318","KOMATSU","NG Childpart","OPEN"],
        ["JT 1 ROKI","DB3-E4453-01","ROKI","ON PROSES IPP","CLOSE"],
        ["SEAL BUSHING","561-50-82311","SIJ","NG Childpart","OPEN"],
        ["X-PIN","SK502-01005","KAYABA","Wait IRD","OPEN"],
    ], columns=["PART NAME","PART NO","CUSTOMER","KETERANGAN","STATUS"])
    st.dataframe(repair, use_container_width=True)
    st.error("**Prioritas Repair:** NG Childpart Komatsu, Boot FR BRK Cable, Conical Rubber INKA, X-Pin Kayaba Wait IRD")
    st.markdown('</div>', unsafe_allow_html=True)

# ================= MOM =================
elif menu == "📅 MOM Weekly Sync":
    st.markdown('<div class="main-card"><div class="section-title">📅 MOM Weekly Sync - Meeting 11 Desember 2026</div>', unsafe_allow_html=True)
    mom = pd.DataFrame([
        ["Mold Cover Hinge X42584-3M45","KNT","23/10/2026","OPEN"],
        ["Mold Base Hinge X42584-3M44","ARTOP","25/10/2026","OPEN"],
        ["Mold Protector PASI (5 item)","KNT / ARTOP","TBC","OPEN"],
        ["Mold Grommet 24.2 JRPI & 19.6 CHONGQING","JRPI / CHONGQING","TBC","OPEN"],
        ["Jig Assy Collar Protector (3 item)","MTS / PCH","TBC","CLOSE"],
        ["Mold O-Ring 336 Cav","NINGBO","TBC","OPEN"],
        ["Mold Cap Rubber 144 Cav","JRPI","TBC","OPEN"],
        ["Mold Dash Protector","KNT","15/10/2026","OPEN"],
        ["Core Insert Cap Rubber","SEWIS","TBC","OPEN"],
        ["Mesin Cutting Tube & Hose","AAT / PROSPER","TBC","OPEN"],
        ["Mold Insulator","ME","18/12/2026","OPEN"],
        ["Mold ABS Protector","KNT","23/12/2026","OPEN"],
        ["Mold W9013M Lens","SEWIS","02/01/2027","OPEN"],
        ["Mold O-Ring KMSI","SEWIS","09/02/2027","OPEN"],
    ], columns=["ACTIVITY","WHO","DATE","STATUS"])
    st.dataframe(mom, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ================= TAMBAH / EDIT =================
else:
    st.markdown('<div class="main-card"><div class="section-title">➕ Tambah / Edit Data - Tanpa Harus Buka Excel</div>', unsafe_allow_html=True)
    st.info("Isi form di bawah, klik Tambah, lalu Download Excel baru. File Excel baru ini bisa kamu upload lagi minggu depan.")
    with st.form("tambah"):
        c1,c2,c3 = st.columns(3)
        with c1:
            pn = st.text_input("Part Name", "PROTECTOR")
            pno = st.text_input("Part No", "7179-XXXX-30")
            cust = st.text_input("Customer", "PASI")
        with c2:
            maker = st.selectbox("Maker", ["PT KNT","ARTOP","JRPI","SEWIS","ME","KNT","NINGBO LARRY","CHONGQING","PT SEWIS"])
            proses = st.selectbox("Proses", ["INJECTION PLASTIC","INJECTION RUBBER","COMPRESSION RUBBER","INJECTION RUBBER CRB"])
            target = st.date_input("Target Finish", date(2026,12,20))
        with c3:
            aktual = st.date_input("Aktual Finish (kosongkan jika belum selesai)", value=None)
            ket = st.text_input("Keterangan", "ON PROSES MFG")
            status = st.selectbox("Status", ["OPEN","CLOSE MFG"])
        submitted = st.form_submit_button("➕ Tambah ke Tabel", use_container_width=True)
        if submitted:
            new_row = pd.DataFrame([{
                "NO": len(df)+1, "PART NAME": pn, "PART NO": pno, "PROSES": proses, "ASET TOOLS": "-",
                "CUSTOMER": cust, "TANGGAL LOI": pd.Timestamp(date.today()), "MAKER": maker,
                "TARGET FINISH": pd.Timestamp(target), "AKTUAL FINISH": pd.Timestamp(aktual) if aktual else pd.NaT,
                "KETERANGAN": ket, "STATUS MFG": status, "TOTAL REPAIR": 0, "DELAY": 0,
                "STATUS_HITUNG": status
            }])
            df2 = pd.concat([df, new_row], ignore_index=True)
            st.success(f"Berhasil tambah {pn} - {pno}. Total sekarang {len(df2)} project.")
            st.dataframe(df2.tail(5), use_container_width=True)
            # Download Excel baru
            buf = io.BytesIO()
            df2.to_excel(buf, index=False)
            st.download_button("⬇️ Download Excel Baru (monitoring_moldshop_baru.xlsx)", buf.getvalue(), "monitoring_moldshop_baru.xlsx")
    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- EXPORT ----------------
st.markdown("---")
csv = df_f.to_csv(index=False).encode("utf-8")
st.download_button("⬇️ Download Hasil Filter (CSV - bisa dibuka di Excel)", csv, "monitoring_moldshop.csv", "text/csv")
st.caption("Moldshop (Tooling) Monitoring | Tema Blue Metallic No.3 | W2 Desember 2026 | Data No.1-30 dari PDF kamu")
