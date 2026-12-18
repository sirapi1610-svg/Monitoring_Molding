import base64
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
import base64
import io
import requests

TOKEN = st.secrets["GITHUB_TOKEN"]
REPO = st.secrets["GITHUB_REPO"]
BRANCH = st.secrets["GITHUB_BRANCH"]
HEADERS = {"Authorization": f"Bearer {TOKEN}"}

def upload_ke_github(file_bytes, path):
    url = f"https://api.github.com/repos/{REPO}/contents/{path}"
    r = requests.get(url, headers=HEADERS, params={"ref": BRANCH})
    data = {
        "message": f"upload {path}",
        "content": base64.b64encode(file_bytes).decode(),
        "branch": BRANCH,
    }
    if r.status_code == 200:
        data["sha"] = r.json()["sha"]
    resp = requests.put(url, headers=HEADERS, json=data)
    if resp.status_code not in (200, 201):
        st.error(f"Gagal upload: {resp.status_code}")
        st.code(resp.text)
        st.stop()
    return f"https://raw.githubusercontent.com/{REPO}/{BRANCH}/{path}"

def simpan_data(df):
    csv_bytes = df.to_csv(index=False).encode()
    upload_ke_github(csv_bytes, "data_dashboard.csv")

def ambil_data():
    url = f"https://raw.githubusercontent.com/{REPO}/{BRANCH}/data_dashboard.csv"
    try:
        return pd.read_csv(url)
    except:
        return pd.DataFrame()

st.set_page_config(page_title="Moldshop Monitoring | Premium", page_icon="🏭", layout="wide")
st.markdown("""
<style>
div[data-testid="stTabs"] div[data-baseweb="tab-list"] {
    overflow-x: auto !important;
    flex-wrap: nowrap !important;
}
div[data-testid="stTabs"] button[data-baseweb="tab"] {
    white-space: nowrap !important;
    font-size: 13px !important;
    padding: 6px 10px !important;
}
    .main { background-color: #F6F7FB; }
    .block-container { padding-top: 1rem; }
    .header-box { background: linear-gradient(90deg, #0F2027 0%, #203A43 50%, #2C5364 100%); padding: 22px 28px; border-radius: 16px; color: white; display: flex; justify-content: space-between; align-items: center; box-shadow: 0 8px 24px rgba(0,0,0,0.15); }
    .header-box h1 { font-size: 28px; margin: 0; font-weight: 800; }
    .header-box p { margin: 4px 0 0 0; opacity: 0.85; font-size: 14px; }
    .header-badge { background: #FFC107; color: #111; padding: 8px 14px; border-radius: 20px; font-weight: 700; font-size: 13px; }
    .kpi-card { background: white; padding: 18px 20px; border-radius: 14px; box-shadow: 0 4px 14px rgba(0,0,0,0.06); border-left: 5px solid #2C5364; }
    .kpi-label { font-size: 12px; color: #6B7280; font-weight: 700; letter-spacing: 1px; text-transform: uppercase; }
    .kpi-value { font-size: 32px; font-weight: 800; color: #111827; margin: 4px 0; }
    .kpi-sub { font-size: 13px; color: #6B7280; }
    .kpi-green { border-left-color: #10B981 !important; }
    .kpi-blue { border-left-color: #3B82F6 !important; }
    .kpi-red { border-left-color: #EF4444 !important; }
    .kpi-yellow { border-left-color: #F59E0B !important; }
</style>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="header-box">
    <div><h1>🏭 MOLDSHOP MONITORING</h1><p>Open Issue Request & Sub Part New Item • Update: {datetime.now().strftime('%d %b %Y, %H:%M')}</p></div>
    <div class="header-badge">● LIVE MONITORING</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

tab1, tab2 = st.tabs(["📋 1. Open Issue Request (30 Project)", "🔩 2. Sub Part New Item (25 Item)"])

with tab1:
    data = [
        {"NO": 1, "PART NAME": "TUBE", "PART NO": "T0323209", "PROSES": "INJECTION PLASTIC", "CUSTOMER": "PT. DIAMOND", "MAKER": "ARTOP MOLD INDUSTRIA", "TARGET FINISH": "20/05/2026", "AKTUAL FINISH": "20/05/2026", "KETERANGAN": "ON SCHEDULE TO REPAIR", "STATUS": "CLOSE MFG", "TOTAL REPAIR": 3, "DELAY": 0},
        {"NO": 2, "PART NAME": "RAIN COVER", "PART NO": "T0373066", "PROSES": "INJECTION RUBBER", "CUSTOMER": "PT. DIAMOND", "MAKER": "JRPI", "TARGET FINISH": "20/05/2026", "AKTUAL FINISH": "20/05/2026", "KETERANGAN": "ON PROSES REPAIR DAN RE SCHEDULE TRIAL", "STATUS": "CLOSE MFG", "TOTAL REPAIR": 3, "DELAY": 30},
        {"NO": 3, "PART NAME": "PLUG BOOTS", "PART NO": "T0373067", "PROSES": "INJECTION RUBBER", "CUSTOMER": "PT. DIAMOND", "MAKER": "JRPI", "TARGET FINISH": "13/05/2026", "AKTUAL FINISH": "27/05/2026", "KETERANGAN": "ON PROSES TRIAL", "STATUS": "CLOSE MFG", "TOTAL REPAIR": 2, "DELAY": 45},
        {"NO": 4, "PART NAME": "PROTECTOR DA/BD BASE", "PART NO": "7179-0637-30", "PROSES": "INJECTION PLASTIC", "CUSTOMER": "PASI", "MAKER": "PT. KNT", "TARGET FINISH": "18/12/2026", "AKTUAL FINISH": "17/12/2026", "KETERANGAN": "ON PROSES MFG", "STATUS": "OPEN", "TOTAL REPAIR": 0, "DELAY": 0},
        {"NO": 5, "PART NAME": "PROTECTOR L SIDE BASE", "PART NO": "7179-0641-30", "PROSES": "INJECTION PLASTIC", "CUSTOMER": "PASI", "MAKER": "PT. KNT", "TARGET FINISH": "18/12/2026", "AKTUAL FINISH": "17/12/2026", "KETERANGAN": "ON PROSES MFG", "STATUS": "OPEN", "TOTAL REPAIR": 0, "DELAY": 0},
        {"NO": 6, "PART NAME": "PROTECTOR R SIDE BASE", "PART NO": "7279-0639-3W", "PROSES": "INJECTION PLASTIC", "CUSTOMER": "PASI", "MAKER": "ARTOP MOLD", "TARGET FINISH": "18/12/2026", "AKTUAL FINISH": "17/12/2026", "KETERANGAN": "ON PROSES MFG", "STATUS": "OPEN", "TOTAL REPAIR": 0, "DELAY": 0},
        {"NO": 7, "PART NAME": "PROTECTOR R SIDE COVER", "PART NO": "7179-0640-30", "PROSES": "INJECTION PLASTIC", "CUSTOMER": "PASI", "MAKER": "PT. KNT", "TARGET FINISH": "18/12/2026", "AKTUAL FINISH": "17/12/2026", "KETERANGAN": "ON PROSES MFG", "STATUS": "OPEN", "TOTAL REPAIR": 0, "DELAY": 0},
        {"NO": 8, "PART NAME": "PROTECTOR DA/BD COVER", "PART NO": "7179-0638-30", "PROSES": "INJECTION PLASTIC", "CUSTOMER": "PASI", "MAKER": "PT. KNT", "TARGET FINISH": "18/12/2026", "AKTUAL FINISH": "17/12/2026", "KETERANGAN": "ON PROSES MFG", "STATUS": "OPEN", "TOTAL REPAIR": 0, "DELAY": 0},
        {"NO": 9, "PART NAME": "GROMMET 24.2", "PART NO": "7075-2548-30", "PROSES": "INJECTION RUBBER", "CUSTOMER": "PASI", "MAKER": "JRPI", "TARGET FINISH": "18/12/2026", "AKTUAL FINISH": "17/12/2026", "KETERANGAN": "ON PROSES MACHINING (48%)", "STATUS": "OPEN", "TOTAL REPAIR": 0, "DELAY": 0},
        {"NO": 10, "PART NAME": "GROMMET 19.6", "PART NO": "7075-2574-30", "PROSES": "INJECTION RUBBER", "CUSTOMER": "PASI", "MAKER": "CHONGQING", "TARGET FINISH": "15/12/2026", "AKTUAL FINISH": "-", "KETERANGAN": "ON PROSES MACHINING (31%)", "STATUS": "OPEN", "TOTAL REPAIR": 0, "DELAY": 0},
        {"NO": 11, "PART NAME": "O-RNG/11.8-5.8/083", "PART NO": "5042707200", "PROSES": "INJECTION RUBBER", "CUSTOMER": "PT. ISE", "MAKER": "NINGBO MERRY", "TARGET FINISH": "25/08/2026", "AKTUAL FINISH": "-", "KETERANGAN": "MENUNGGU APPROVAL SAMPLE", "STATUS": "OPEN DELIVERY", "TOTAL REPAIR": 0, "DELAY": 0},
        {"NO": 12, "PART NAME": "FAN ASSY", "PART NO": "3301-103-5110-A", "PROSES": "INJECTION RUBBER", "CUSTOMER": "PT. T KAD", "MAKER": "PT. KNT", "TARGET FINISH": "30/10/2026", "AKTUAL FINISH": "16/10/2026", "KETERANGAN": "SCHEDULE DELIVERY TO MAKER", "STATUS": "CLOSE MFG", "TOTAL REPAIR": 4, "DELAY": 0},
        {"NO": 13, "PART NAME": "SHROUD COMP", "PART NO": "3631-511-5500", "PROSES": "INJECTION PLASTIC", "CUSTOMER": "PT. T KAD", "MAKER": "PT. KNT", "TARGET FINISH": "30/10/2026", "AKTUAL FINISH": "28/10/2026", "KETERANGAN": "ON PROSES INSPECT", "STATUS": "CLOSE MFG", "TOTAL REPAIR": 3, "DELAY": 0},
        {"NO": 14, "PART NAME": "CAP RUBBER(30510-MEN-A710-MI)", "PART NO": "G04129-02", "PROSES": "COMPRESS RUBBER", "CUSTOMER": "PT. TOYO", "MAKER": "JIF (THAILAND)", "TARGET FINISH": "10/10/2026", "AKTUAL FINISH": "-", "KETERANGAN": "ON PROSES SES & INSPECT", "STATUS": "OPEN", "TOTAL REPAIR": 0, "DELAY": 0},
        {"NO": 15, "PART NAME": "DASH PRT LH BASE #2", "PART NO": "7176-9922-30", "PROSES": "INJECTION PLASTIC", "CUSTOMER": "PASI", "MAKER": "PT. KNT", "TARGET FINISH": "15/10/2026", "AKTUAL FINISH": "-", "KETERANGAN": "ON SCHEDULE TRIAL TO MAKER", "STATUS": "CLOSE MFG", "TOTAL REPAIR": 0, "DELAY": 0},
        # --- SUDAH DIBETULKAN: PT. SEWIS (bukan SEIWS) ---
        {"NO": 16, "PART NAME": "CUSHION", "PART NO": "56B-54-36960", "PROSES": "INJECTION PLASTIC", "CUSTOMER": "KOMATSU INDONESIA", "MAKER": "PT. SEWIS", "TARGET FINISH": "10/12/2026", "AKTUAL FINISH": "25/09/2026", "KETERANGAN": "ON SCHEDULE TRIAL TO", "STATUS": "CLOSE MFG", "TOTAL REPAIR": 0, "DELAY": 0},
        {"NO": 17, "PART NAME": "GROMMET", "PART NO": "425-43-11180", "PROSES": "INJECTION RUBBER", "CUSTOMER": "KOMATSU INDONESIA", "MAKER": "IHE", "TARGET FINISH": "14/12/2026", "AKTUAL FINISH": "25/10/2026", "KETERANGAN": "ON SCHEDULE TRIAL TO", "STATUS": "CLOSE MFG", "TOTAL REPAIR": 0, "DELAY": 0},
        {"NO": 18, "PART NAME": "RUBBER", "PART NO": "56D-03-31980", "PROSES": "INJECTION RUBBER", "CUSTOMER": "KOMATSU INDONESIA", "MAKER": "PT. SEWIS", "TARGET FINISH": "13/11/2026", "AKTUAL FINISH": "26/10/2026", "KETERANGAN": "ON SCHEDULE TRIAL TO", "STATUS": "CLOSE MFG", "TOTAL REPAIR": 0, "DELAY": 0},
        {"NO": 19, "PART NAME": "RUBBER", "PART NO": "56B-03-31971", "PROSES": "INJECTION RUBBER", "CUSTOMER": "KOMATSU INDONESIA", "MAKER": "PT. SEWIS", "TARGET FINISH": "13/11/2026", "AKTUAL FINISH": "26/10/2026", "KETERANGAN": "ON SCHEDULE TRIAL TO", "STATUS": "CLOSE MFG", "TOTAL REPAIR": 0, "DELAY": 0},
        {"NO": 20, "PART NAME": "RUBBER T3MM", "PART NO": "AA-62-001", "PROSES": "INJECTION RUBBER", "CUSTOMER": "KOMATSU INDONESIA", "MAKER": "PT. SEWIS", "TARGET FINISH": "26/11/2026", "AKTUAL FINISH": "13/10/2026", "KETERANGAN": "ON SCHEDULE PREPARE SAMPLE", "STATUS": "CLOSE MFG", "TOTAL REPAIR": 1, "DELAY": 0},
        {"NO": 21, "PART NAME": "ELBOW", "PART NO": "AA-02-005", "PROSES": "INJECTION PLASTIC", "CUSTOMER": "PT. KOMATSU INDONESIA", "MAKER": "PT. SEWIS", "TARGET FINISH": "28/11/2026", "AKTUAL FINISH": "25/11/2026", "KETERANGAN": "PROSES PREPARE", "STATUS": "CLOSE MFG", "TOTAL REPAIR": 2, "DELAY": 0},
        {"NO": 22, "PART NAME": "GASKET", "PART NO": "96900-05667", "PROSES": "INJECTION RUBBER", "CUSTOMER": "PT. OS", "MAKER": "PT. SEWIS", "TARGET FINISH": "28/11/2026", "AKTUAL FINISH": "04/11/2026", "KETERANGAN": "PROSES REPAIR", "STATUS": "CLOSE MFG", "TOTAL REPAIR": 2, "DELAY": 0},
        {"NO": 23, "PART NAME": "RUBBER COVER", "PART NO": "430-1035-00", "PROSES": "COMPRESS RUBBER", "CUSTOMER": "PT. MEDINDO", "MAKER": "PT. SEWIS", "TARGET FINISH": "21/12/2026", "AKTUAL FINISH": "-", "KETERANGAN": "PROSES MACHINING (55%)", "STATUS": "OPEN", "TOTAL REPAIR": 0, "DELAY": 0},
        {"NO": 24, "PART NAME": "BOOT GUIDE PIN #2", "PART NO": "51-23311-55710-00", "PROSES": "COMPRESS RUBBER", "CUSTOMER": "PT. AEROKO", "MAKER": "ME", "TARGET FINISH": "21/12/2026", "AKTUAL FINISH": "26/12/2026", "KETERANGAN": "SAMPLE PCS 0, JUDGEMENT OK", "STATUS": "CLOSE MFG", "TOTAL REPAIR": 0, "DELAY": 0},
        {"NO": 25, "PART NAME": "INSULATOR #3", "PART NO": "ZHG006-701", "PROSES": "COMPRESS RUBBER", "CUSTOMER": "PT. DHANDO", "MAKER": "ME", "TARGET FINISH": "16/10/2026", "AKTUAL FINISH": "-", "KETERANGAN": "ON PROSES MACHINING (50%)", "STATUS": "OPEN", "TOTAL REPAIR": 0, "DELAY": 0},
        {"NO": 26, "PART NAME": "ABS PROTECTOR", "PART NO": "7176-9888-30", "PROSES": "INJECTION RUBBER", "CUSTOMER": "PT. AUTOCOMP INDONESIA", "MAKER": "KNT", "TARGET FINISH": "23/12/2026", "AKTUAL FINISH": "-", "KETERANGAN": "ON PROSES PASANG", "STATUS": "OPEN", "TOTAL REPAIR": 0, "DELAY": 0},
        {"NO": 27, "PART NAME": "W9013M/GSKT LENS #1", "PART NO": "0995574700", "PROSES": "INJECTION RUBBER", "CUSTOMER": "PT. ISE", "MAKER": "PT. SEWIS", "TARGET FINISH": "09/01/2027", "AKTUAL FINISH": "-", "KETERANGAN": "PROSES MFG (52%)", "STATUS": "OPEN", "TOTAL REPAIR": 0, "DELAY": 0},
        {"NO": 28, "PART NAME": "W9013M/GSKT LENS #2", "PART NO": "0995574700", "PROSES": "INJECTION RUBBER", "CUSTOMER": "PT. ISE", "MAKER": "PT. SEWIS", "TARGET FINISH": "09/01/2027", "AKTUAL FINISH": "-", "KETERANGAN": "PROSES MFG SAMPLE", "STATUS": "OPEN", "TOTAL REPAIR": 0, "DELAY": 0},
        {"NO": 29, "PART NAME": "O-RING", "PART NO": "07000-B3032", "PROSES": "INJECTION RUBBER", "CUSTOMER": "PT. KMI", "MAKER": "PT. SEWIS", "TARGET FINISH": "09/02/2027", "AKTUAL FINISH": "-", "KETERANGAN": "PARTIAL PO MATERIAL", "STATUS": "OPEN", "TOTAL REPAIR": 0, "DELAY": 0},
        {"NO": 30, "PART NAME": "O-RING", "PART NO": "07000-83038", "PROSES": "INJECTION RUBBER", "CUSTOMER": "PT. KMI", "MAKER": "PT. SEWIS", "TARGET FINISH": "09/02/2027", "AKTUAL FINISH": "-", "KETERANGAN": "PARTIAL PO MATERIAL", "STATUS": "OPEN", "TOTAL REPAIR": 0, "DELAY": 0},
        {"NO": 30, "PART NAME": "GASKET", "PART NO": "L90184637", "PROSES": "INJECTION RUBBER", "CUSTOMER": "PT. SIIX EMS INDOENSIA", "MAKER": "PT. SEWIS", "TARGET FINISH": "09/02/2027", "AKTUAL FINISH": "-", "KETERANGAN": "PROSES DESIGN REVIEW", "STATUS": "OPEN", "TOTAL REPAIR": 0, "DELAY": 0},
    ]
    df = pd.DataFrame(data)
   
   
    c_f1, c_f2, c_f3 = st.columns(3)
    with c_f1: f_maker = st.multiselect("Filter Maker", options=sorted(df['MAKER'].unique()), default=sorted(df['MAKER'].unique()), key="m1")
    with c_f2: f_status = st.multiselect("Filter Status", options=sorted(df['STATUS'].unique()), default=sorted(df['STATUS'].unique()), key="s1")
    with c_f3: f_cust = st.multiselect("Filter Customer", options=sorted(df['CUSTOMER'].unique()), default=sorted(df['CUSTOMER'].unique()), key="c1")
    df_f = df[(df['MAKER'].isin(f_maker)) & (df['STATUS'].isin(f_status)) & (df['CUSTOMER'].isin(f_cust))]
    TOTALal = len(df_f); close = len(df_f[df_f['STATUS']=="CLOSE MFG"]); open_p = len(df_f[df_f['STATUS'].str.contains("OPEN")]); TOTALal_delay = df_f['DELAY'].sum()
    k1, k2, k3, k4 = st.columns(4)
    with k1: st.markdown(f'<div class="kpi-card kpi-blue"><div class="kpi-label">TOTALal Project</div><div class="kpi-value">{TOTALal}</div><div class="kpi-sub">30 Project Asli</div></div>', unsafe_allow_html=True)
    with k2: st.markdown(f'<div class="kpi-card kpi-green"><div class="kpi-label">Close MFG</div><div class="kpi-value">{close}</div><div class="kpi-sub">✅ Selesai</div></div>', unsafe_allow_html=True)
    with k3: st.markdown(f'<div class="kpi-card kpi-yellow"><div class="kpi-label">Open / Open Delivery</div><div class="kpi-value">{open_p}</div><div class="kpi-sub">🔧 Masih berjalan</div></div>', unsafe_allow_html=True)
    with k4: st.markdown(f'<div class="kpi-card kpi-red"><div class="kpi-label">TOTALal Delay MFG</div><div class="kpi-value">{int(TOTALal_delay)} Hari</div><div class="kpi-sub">⚠️ Akumulasi delay</div></div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2 = st.columns([1, 1.4])
    with c1:
        st.subheader("📊 Status Project")
        fig1 = px.pie(df_f, names='STATUS', values='NO', hole=0.55)
        fig1.update_layout(height=320)
        st.plotly_chart(fig1, use_container_width=True)
    with c2:
        st.subheader("🏭 Project per Maker")
        df_maker = df_f.groupby(['MAKER','STATUS']).size().reset_index(name='count')
        fig2 = px.bar(df_maker, x='MAKER', y='count', color='STATUS', barmode='group')
        fig2.update_layout(height=450, margin=dict(l=20, r=20, t=20, b=130), xaxis=dict(tickangle=-30), legend=dict(orientation="h", y=-0.35, x=0.5, xanchor="center"))
        st.plotly_chart(fig2, use_container_width=True)
   # --- TOMBOL TAMBAH DATA ---
if "df_dashboard" not in st.session_state:
    st.session_state.df_dashboard = df_f.copy()
if "GAMBAR" not in st.session_state.df_dashboard.columns:
    st.session_state.df_dashboard["GAMBAR"] = ""

col_judul, col_tombol = st.columns([4, 1])
with col_judul:
    st.subheader(f"📋 Detail Project - Open Issue Request ({len(st.session_state.df_dashboard)} Project)")
with col_tombol:
    if st.button("➕ Tambah Data", type="primary", use_container_width=True):
        st.session_state.show_form = True

batal = False
simpan = False
if st.session_state.get("show_form", False):
    with st.form("form_tambah_data", clear_on_submit=True):
        st.write("**Input Data Baru**")
        c1, c2 = st.columns(2)
        with c1:
            part_name = st.text_input("PART NAME *")
            part_no = st.text_input("PART NO *")
            customer = st.text_input("CUSTOMER")
            maker = st.text_input("MAKER")
        with c2:
            status = st.selectbox("STATUS", ["OPEN", "OPEN DELAY", "CLOSE", "CLOSE MONITORING", "PENDING"])
            target_finish = st.date_input("TARGET FINISH")
            keterangan = st.text_input("KETERANGAN")
            gambar = st.file_uploader("📷 Upload Gambar Item", type=["jpg", "jpeg", "png"])
            if gambar:
                st.image(gambar, width=250)
            col_simpan, col_batal = st.columns(2)
            with col_simpan:
                simpan = st.form_submit_button("💾 Simpan Data", type="primary", use_container_width=True)
            with col_batal:
                batal = st.form_submit_button("❌ Batal", use_container_width=True)
if batal:
                st.session_state.show_form = False
                st.rerun()
if simpan:
                    link_gambar = ""
                    if gambar is not None:
                            link_gambar = upload_ke_github(gambar.getvalue(), f"uploads/{gambar.name}")
                    data_baru = {"NO": len(st.session_state.df_dashboard)+1, "PART NAME": part_name, "PART NO": part_no, "CUSTOMER": customer, "MAKER": maker, "STATUS": status, "TARGET FINISH": target_finish, "KETERANGAN": keterangan, "GAMBAR": link_gambar}
                    st.session_state.df_dashboard = pd.concat([st.session_state.df_dashboard, pd.DataFrame([data_baru])], ignore_index=True)
                    simpan_data(st.session_state.df_dashboard)
                    st.session_state.show_form = False
                    st.rerun()

df_f = st.session_state.df_dashboard
def color_status(val):
        if "CLOSE" in str(val): return "background-color: #D1FAE5; color: #065F46; font-weight: 700"
        if "OVERDUE" in str(val): return "background-color: #FEE2E2; color: #991B1B; font-weight: 700"
        return "background-color: #DBEAFE; color: #1E40AF; font-weight: 700"
# --- TABEL BISA DIKLIK ---
event = st.dataframe(
    df_f.style.map(color_status, subset=['STATUS']),
    use_container_width=True,
    hide_index=True,
    on_select="rerun",
    selection_mode="single-row",
    key="tabel_project",
        column_config={
        "GAMBAR": st.column_config.ImageColumn("GAMBAR", width="medium")
    }
)

# --- TOMBOL EDIT & HAPUS MUNCUL KALAU ADA BARIS DIKLIK ---
rows_terpilih = event.selection.rows

if rows_terpilih and rows_terpilih[0] < len(st.session_state.df_dashboard):
    idx = rows_terpilih[0]
    data = st.session_state.df_dashboard.iloc[idx]
    st.info(f"Terpilih: **{data['PART NAME']}** - {data['PART NO']}")

    col_edit, col_hapus = st.columns(2)
    with col_edit:
        if st.button("✏️ Edit / Tambah Gambar & File", type="primary", use_container_width=True):
            st.session_state.mode_edit = True
            st.session_state.idx_edit = idx
    with col_hapus:
        if st.button("🗑️ Hapus Project Ini", use_container_width=True):
            st.session_state.mode_hapus = True
            st.session_state.idx_edit = idx

# --- FORM EDIT ---
if st.session_state.get("mode_edit", False):
    idx = st.session_state.idx_edit
    data = st.session_state.df_dashboard.iloc[idx]
    with st.form("form_edit"):
        st.write(f"**Edit: {data['PART NAME']}**")
        c1, c2 = st.columns(2)
        with c1:
            part_name = st.text_input("PART NAME", value=str(data["PART NAME"]))
            part_no = st.text_input("PART NO", value=str(data["PART NO"]))
            customer = st.text_input("CUSTOMER", value=str(data["CUSTOMER"]))
            maker = st.text_input("MAKER", value=str(data["MAKER"]))
        with c2:
            status = st.selectbox("STATUS", ["OPEN", "OPEN DELAY", "CLOSE", "CLOSE MONITORING", "PENDING"])
            keterangan = st.text_input("KETERANGAN", value=str(data["KETERANGAN"]))
        gambar = st.file_uploader("📷 Tambah Gambar", type=["jpg", "jpeg", "png"])
        file_lain = st.file_uploader("📎 Tambah File (PDF/Excel/dll)", type=["pdf", "xlsx", "xls", "docx"])
        if gambar:
            st.image(gambar, width=250)
        if file_lain:
            st.success(f"File terupload: {file_lain.name}")

        if st.form_submit_button("💾 Simpan Perubahan", type="primary"):
            st.session_state.df_dashboard.loc[idx, "PART NAME"] = part_name
            st.session_state.df_dashboard.loc[idx, "PART NO"] = part_no
            st.session_state.df_dashboard.loc[idx, "CUSTOMER"] = customer
            st.session_state.df_dashboard.loc[idx, "MAKER"] = maker
            st.session_state.df_dashboard.loc[idx, "STATUS"] = status
            st.session_state.df_dashboard.loc[idx, "KETERANGAN"] = keterangan
            if gambar:
                if "GAMBAR" not in st.session_state.df_dashboard.columns:
                    st.session_state.df_dashboard["GAMBAR"] = ""
                encoded = base64.b64encode(gambar.getvalue()).decode()
                st.session_state.df_dashboard.loc[idx, "GAMBAR"] = f"data:{gambar.type};base64,{encoded}"
            st.session_state.mode_edit = False
            st.rerun()

# --- KONFIRMASI HAPUS ---
if st.session_state.get("mode_hapus", False):
    idx = st.session_state.idx_edit
    data = st.session_state.df_dashboard.iloc[idx]
    st.warning(f"Yakin hapus **{data['PART NAME']}**? Nggak bisa dibalikin.")
    col_ya, col_batal = st.columns(2)
    with col_ya:
        if st.button("Ya, Hapus", type="primary", use_container_width=True):
            st.session_state.df_dashboard = st.session_state.df_dashboard.drop(idx).reset_index(drop=True)
            st.session_state.df_dashboard["NO"] = range(1, len(st.session_state.df_dashboard) + 1)
            st.session_state.mode_hapus = False
            st.rerun()
    with col_batal:
        if st.button("Batal", use_container_width=True):
            st.session_state.mode_hapus = False
            st.rerun()

with tab2:
    st.subheader("2.1 s/d 2.5 Sub Part New Item")
    data_sub = [
        {"NO": 1, "CUSTOMER": "PT. KOMATSU INDONESIA", "PART NAME": "SPRING", "PART NO": "568-50-12318", "SUB-PART": "PLAT A SPRING", "STOCK AFTER STD (Cm)": 10, "CODING SUB-PART": "PLATE A SPRING (568-50-12318-1)", "SUPPLIER": "PT. SINERGI INDONESIA JAYA", "TOOLING PROSES": "CLOSE", "MOLD CONDITION": "S/I", "QTY PTS": 0, "KETERANGAN": "NEW ITEM"},
        {"NO": 2, "CUSTOMER": "PT. KOMATSU INDONESIA", "PART NAME": "SPRING", "PART NO": "568-50-12318", "SUB-PART": "PLAT B SPRING", "STOCK AFTER STD (Cm)": 10, "CODING SUB-PART": "PLATE B SPRING (568-50-12318-2)", "SUPPLIER": "PT. SINERGI INDONESIA JAYA", "TOOLING PROSES": "CLOSE", "MOLD CONDITION": "S/I", "QTY PTS": 0, "KETERANGAN": "NEW ITEM"},
        {"NO": 3, "CUSTOMER": "PT. KOMATSU INDONESIA", "PART NAME": "SPRING", "PART NO": "568-50-12318", "SUB-PART": "PLAT C SPRING", "STOCK AFTER STD (Cm)": 80, "CODING SUB-PART": "PLATE C SPRING (568-50-12319-3)", "SUPPLIER": "PT. SINERGI INDONESIA JAYA", "TOOLING PROSES": "CLOSE", "MOLD CONDITION": "S/I", "QTY PTS": 0, "KETERANGAN": "NEW ITEM"},
        {"NO": 4, "CUSTOMER": "PT. KOMATSU INDONESIA", "PART NAME": "SPRING", "PART NO": "568-50-12318", "SUB-PART": "CHAIN SPRING", "STOCK AFTER STD (Cm)": 5, "CODING SUB-PART": "CHAIN SPRING (568-50-12318-4)", "SUPPLIER": "PT. SINERGI INDONESIA JAYA", "TOOLING PROSES": "CLOSE", "MOLD CONDITION": "S/I", "QTY PTS": 10, "KETERANGAN": "NEW ITEM"},
        {"NO": 5, "CUSTOMER": "PT. KOMATSU INDONESIA", "PART NAME": "SPRING", "PART NO": "568-50-12318", "SUB-PART": "WASHER", "STOCK AFTER STD (Cm)": 5, "CODING SUB-PART": "WASHER (568-50-12318-5)", "SUPPLIER": "PT. SINERGI INDONESIA JAYA", "TOOLING PROSES": "CLOSE", "MOLD CONDITION": "S/I", "QTY PTS": 10, "KETERANGAN": "NEW ITEM"},
        {"NO": 6, "CUSTOMER": "PT. KOMATSU INDONESIA", "PART NAME": "SPRING", "PART NO": "568-50-12318", "SUB-PART": "NUT", "STOCK AFTER STD (Cm)": 0, "CODING SUB-PART": "NUT 01380-12419, M24x5", "SUPPLIER": "PT. SINERGI INDONESIA JAYA", "TOOLING PROSES": "CLOSE", "MOLD CONDITION": "S/I", "QTY PTS": 0, "KETERANGAN": "NEW ITEM"},
        {"NO": 7, "CUSTOMER": "PT. INKA", "PART NAME": "CONICAL RUBBER BONDED", "PART NO": "TB10-XXX-00-001", "SUB-PART": "SHAFT RING", "STOCK AFTER STD (Cm)": 20, "CODING SUB-PART": "SHAFT RING TB1011", "SUPPLIER": "PT. SINERGI INDONESIA JAYA", "TOOLING PROSES": "CLOSE", "MOLD CONDITION": "S/I", "QTY PTS": 0, "KETERANGAN": "NEW ITEM"},
        {"NO": 8, "CUSTOMER": "PT. INKA", "PART NAME": "CONICAL RUBBER BONDED", "PART NO": "TB10-XXX-00-001", "SUB-PART": "MIDDLE RING TB", "STOCK AFTER STD (Cm)": 20, "CODING SUB-PART": "MIDDLE RING TB1011", "SUPPLIER": "PT. SINERGI INDONESIA JAYA", "TOOLING PROSES": "CLOSE", "MOLD CONDITION": "S/I", "QTY PTS": 0, "KETERANGAN": "NEW ITEM"},
        {"NO": 9, "CUSTOMER": "PT. INKA", "PART NAME": "CONICAL RUBBER BONDED", "PART NO": "TB10-XXX-00-001", "SUB-PART": "OUTER RING TB", "STOCK AFTER STD (Cm)": 20, "CODING SUB-PART": "OUTER RING TB1011", "SUPPLIER": "PT. SINERGI INDONESIA JAYA", "TOOLING PROSES": "CLOSE", "MOLD CONDITION": "S/I", "QTY PTS": 0, "KETERANGAN": "NEW ITEM"},
        {"NO": 10, "CUSTOMER": "PT. INKA", "PART NAME": "CONICAL RUBBER BONDED", "PART NO": "TB10-XXX-00-001", "SUB-PART": "INNER RING TB", "STOCK AFTER STD (Cm)": 20, "CODING SUB-PART": "INNER RING TB1011", "SUPPLIER": "PT. SINERGI INDONESIA JAYA", "TOOLING PROSES": "CLOSE", "MOLD CONDITION": "S/I", "QTY PTS": 0, "KETERANGAN": "NEW ITEM"},
        {"NO": 11, "CUSTOMER": "PT. SU", "PART NAME": "PLATE", "PART NO": "561-50-82513-0-1", "SUB-PART": "PLATE", "STOCK AFTER STD (Cm)": 80, "CODING SUB-PART": "PLATE 561-50-82513-0-1", "SUPPLIER": "MARGA METAL", "TOOLING PROSES": "CLOSE", "MOLD CONDITION": "PT. MARGA METAL", "QTY PTS": 0, "KETERANGAN": "NEW ITEM"},
        {"NO": 12, "CUSTOMER": "PT. YAZAKI", "PART NAME": "SAGE RUBBER OPEN FORM", "PART NO": "7149-6955-DW", "SUB-PART": "COLLAR", "STOCK AFTER STD (Cm)": 3200, "CODING SUB-PART": "COLLAR 7149-6955-DW", "SUPPLIER": "PT. FUJI TARASH", "TOOLING PROSES": "CLOSE", "MOLD CONDITION": "PT. FUJI TARASH", "QTY PTS": 0, "KETERANGAN": "NEW ITEM"},
        {"NO": 13, "CUSTOMER": "PT. YAZAKI", "PART NAME": "BASE HINGE OPEN FORM", "PART NO": "7047-1286", "SUB-PART": "CLAMP", "STOCK AFTER STD (Cm)": 900, "CODING SUB-PART": "CLAMP 7047-1286", "SUPPLIER": "PASI", "TOOLING PROSES": "CLOSE", "MOLD CONDITION": "PASI", "QTY PTS": 0, "KETERANGAN": "NEW ITEM"},
        {"NO": 14, "CUSTOMER": "PT. T RAD", "PART NAME": "FAN COMP", "PART NO": "3901-103-510-A", "SUB-PART": "SMP5010", "STOCK AFTER STD (Cm)": 40, "CODING SUB-PART": "SMP5010 3901-103-510", "SUPPLIER": "T RAD", "TOOLING PROSES": "OPEN", "MOLD CONDITION": "T RAD", "QTY PTS": 0, "KETERANGAN": "NEW ITEM"},
        {"NO": 15, "CUSTOMER": "PT. T RAD", "PART NAME": "FAN COMP", "PART NO": "3901-103-510-A", "SUB-PART": "MATERIAL", "STOCK AFTER STD (Cm)": 850, "CODING SUB-PART": "PADS LEONA 14035- N83015 BLACK", "SUPPLIER": "KPS", "TOOLING PROSES": "CLOSE", "MOLD CONDITION": "KPS", "QTY PTS": 0, "KETERANGAN": "NEW ITEM"},
        {"NO": 16, "CUSTOMER": "PT. DIAMOND", "PART NAME": "TUBE", "PART NO": "70323208", "SUB-PART": "PPS TORAY", "STOCK AFTER STD (Cm)": 400, "CODING SUB-PART": "PPS TORAY A574M BLACK", "SUPPLIER": "KPS", "TOOLING PROSES": "CLOSE", "MOLD CONDITION": "KPS", "QTY PTS": 0, "KETERANGAN": "NEW ITEM"},
        {"NO": 17, "CUSTOMER": "PT. DIAMOND", "PART NAME": "RAIN COVER / PLUG BOOTS", "PART NO": "70373666 / 70373667", "SUB-PART": "KCC SILICONE", "STOCK AFTER STD (Cm)": 220, "CODING SUB-PART": "KCC SILICONE SH00 50U", "SUPPLIER": "KPS", "TOOLING PROSES": "CLOSE", "MOLD CONDITION": "KPS", "QTY PTS": 0, "KETERANGAN": "NEW ITEM"},
        {"NO": 18, "CUSTOMER": "PT. KAYABA", "PART NAME": "SHOCK ABSORBER X-PIN", "PART NO": "SK5002-01004", "SUB-PART": "COLLAR 1310 + PIN 545C", "STOCK AFTER STD (Cm)": 110, "CODING SUB-PART": "COLLAR 1310 / PIN 545C", "SUPPLIER": "PT. SII", "TOOLING PROSES": "CLOSE / OPEN", "MOLD CONDITION": "PT. SII", "QTY PTS": 0, "KETERANGAN": "REGULAR / DI REGULAR RKAN"},
        {"NO": 19, "CUSTOMER": "PT. KAYABA", "PART NAME": "SHOCK ABSORBER X-PIN", "PART NO": "SK5002-01005", "SUB-PART": "COLLAR 515C + PIN 545C", "STOCK AFTER STD (Cm)": 190, "CODING SUB-PART": "COLLAR 515C / PIN 545C (110 + 80)", "SUPPLIER": "PT. SII", "TOOLING PROSES": "CLOSE / OPEN", "MOLD CONDITION": "PT. SII", "QTY PTS": 0, "KETERANGAN": "REGULAR / DI REGULAR KAN"},
        {"NO": 20, "CUSTOMER": "PT. KAWASAKI", "PART NAME": "ASSY TUBE", "PART NO": "921981-9972C", "SUB-PART": "BRAIDED SLEEVE", "STOCK AFTER STD (Cm)": 0, "CODING SUB-PART": "BRAIDED SLEEVE PET NYLON 14035M X 170MM", "SUPPLIER": "-", "TOOLING PROSES": "CLOSE", "MOLD CONDITION": "-", "QTY PTS": 0, "KETERANGAN": "NEW ITEM"},
        {"NO": 21, "CUSTOMER": "PT. YAZAKI", "PART NAME": "LH PROTEC BASE", "PART NO": "7176-7749-30", "SUB-PART": "COLLAR", "STOCK AFTER STD (Cm)": 1500, "CODING SUB-PART": "COLLAR 7149-9685-0W", "SUPPLIER": "PT. FUJI TARASH", "TOOLING PROSES": "CLOSE", "MOLD CONDITION": "PT. FUJI TARASH", "QTY PTS": 0, "KETERANGAN": "NEW ITEM"},
        {"NO": 22, "CUSTOMER": "PT. YAZAKI", "PART NAME": "PROTEC SIDE BASE", "PART NO": "7178-0639-3W", "SUB-PART": "COLLAR", "STOCK AFTER STD (Cm)": 4500, "CODING SUB-PART": "COLLAR 7149-9685-0W", "SUPPLIER": "PT. FUJI TARASH", "TOOLING PROSES": "OPEN", "MOLD CONDITION": "PT. FUJI TARASH", "QTY PTS": 0, "KETERANGAN": "NEW ITEM"},
        {"NO": 23, "CUSTOMER": "PT. YAZAKI", "PART NAME": "PROTEC SIDE BASE", "PART NO": "7178-0640-30", "SUB-PART": "MASTER BATCH", "STOCK AFTER STD (Cm)": 25, "CODING SUB-PART": "MASTER BATCH PH-6728", "SUPPLIER": "PT. TTI", "TOOLING PROSES": "OPEN", "MOLD CONDITION": "PT. TTI", "QTY PTS": 0, "KETERANGAN": "NEW ITEM"},
        {"NO": 24, "CUSTOMER": "PT. YAZAKI", "PART NAME": "PROTEC SIDE BASE", "PART NO": "7178-0639-3W", "SUB-PART": "COLLAR", "STOCK AFTER STD (Cm)": 4500, "CODING SUB-PART": "COLLAR 7149-9685-0W", "SUPPLIER": "PT. FUJI TARASH", "TOOLING PROSES": "OPEN", "MOLD CONDITION": "PT. FUJI TARASH", "QTY PTS": 0, "KETERANGAN": "NEW ITEM"},
        {"NO": 25, "CUSTOMER": "PT. KAYABA", "PART NAME": "ABS PROTECTOR", "PART NO": "7176-8888-30W", "SUB-PART": "COLLAR", "STOCK AFTER STD (Cm)": 0, "CODING SUB-PART": "COLLAR 7145-0341-0S (WANTOR / CLOSET)", "SUPPLIER": "PT. TOYOTA TSUSHO", "TOOLING PROSES": "OPEN", "MOLD CONDITION": "PT. TOYOTA TSUSHO", "QTY PTS": 2000, "KETERANGAN": "NEW ITEM"},
    ]
    df_sub = pd.DataFrame(data_sub)
    # Auto-betulkan juga di Tab 2 kalau ada yang kelewat
    df_sub['MAKER'] = df_sub['SUPPLIER'].str.replace("SEIWS", "SEWIS", regex=False) if 'MAKER' in df_sub.columns else df_sub['SUPPLIER']
    # Tampilkan
    s1, s2, s3, s4 = st.columns(4)
    with s1: st.markdown(f'<div class="kpi-card kpi-blue"><div class="kpi-label">TOTALal Sub Part</div><div class="kpi-value">{len(df_sub)}</div><div class="kpi-sub">2.1 s/d 2.5 Gabung</div></div>', unsafe_allow_html=True)
    with s2: st.markdown(f'<div class="kpi-card kpi-green"><div class="kpi-label">Tooling Close</div><div class="kpi-value">{len(df_sub[df_sub["TOOLING PROSES"]=="CLOSE"])}</div><div class="kpi-sub">✅ CLOSE</div></div>', unsafe_allow_html=True)
    with s3: st.markdown(f'<div class="kpi-card kpi-yellow"><div class="kpi-label">TOTALal Stock</div><div class="kpi-value">{int(df_sub["STOCK AFTER STD (Cm)"].sum())} Cm</div><div class="kpi-sub">Stock After STD</div></div>', unsafe_allow_html=True)
    with s4: st.markdown(f'<div class="kpi-card kpi-red"><div class="kpi-label">Tooling Open</div><div class="kpi-value">{len(df_sub[df_sub["TOOLING PROSES"].str.contains("OPEN")])}</div><div class="kpi-sub">⚠️ Masih OPEN</div></div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    f_sub = st.multiselect("Filter Sub-Part", options=sorted(df_sub['SUB-PART'].unique()), default=sorted(df_sub['SUB-PART'].unique()), key="sub1")
    f_cust2 = st.multiselect("Filter Customer Sub Part", options=sorted(df_sub['CUSTOMER'].unique()), default=sorted(df_sub['CUSTOMER'].unique()), key="subcust")
    df_sub_f = df_sub[(df_sub['SUB-PART'].isin(f_sub)) & (df_sub['CUSTOMER'].isin(f_cust2))]
    st.dataframe(df_sub_f, use_container_width=True, hide_index=True)
    st.subheader("📊 Stock After STD per Sub-Part")
    fig_sub = px.bar(df_sub_f, x='SUB-PART', y='STOCK AFTER STD (Cm)', color='CUSTOMER', text='STOCK AFTER STD (Cm)')
    fig_sub.update_layout(height=340)
    st.plotly_chart(fig_sub, use_container_width=True)
    csv2 = df_sub_f.to_csv(index=False).encode('utf-8')
    st.download_button("📥 Download Sub Part ke Excel (CSV)", data=csv2, file_name="sub_part_new_item.csv", mime="text/csv")

st.caption("© 2026 Moldshop Monitoring • Open Issue Request + Sub Part New Item 2.1 s/d 2.5 • Maker: SEWIS")
st.divider()
st.subheader("Tambah Project")

nama = st.text_input("Nama project")
gambar = st.file_uploader("Upload gambar", type=["png", "jpg", "jpeg"])
file_lain = st.file_uploader("Upload file pendukung")

if st.button("Simpan Project"):
    link_gambar = ""
    link_file = ""
    if gambar is not None:
        link_gambar = upload_ke_github(gambar.getvalue(), f"uploads/{gambar.name}")
    if file_lain is not None:
        link_file = upload_ke_github(file_lain.getvalue(), f"uploads/{file_lain.name}")
    df = ambil_data()
    baris_baru = pd.DataFrame([{
        "nama": nama,
        "gambar": link_gambar,
        "file": link_file,
    }])
    df = pd.concat([df, baris_baru], ignore_index=True)
    simpan_data(df)
    st.success("Kesimpan permanen!")
    st.rerun()

st.subheader("Data Tersimpan")
df = ambil_data()
st.dataframe(df)
