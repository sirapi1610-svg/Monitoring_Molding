import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime, timedelta

# ================= CONFIG =================
st.set_page_config(page_title="Moldshop Monitoring | Premium", page_icon="🏭", layout="wide")

# ================= CSS PREMIUM =================
st.markdown("""
<style>
    .main { background-color: #F6F7FB; }
    .block-container { padding-top: 1rem; padding-bottom: 1rem; }
    /* Header Card */
    .header-box {
        background: linear-gradient(90deg, #0F2027 0%, #203A43 50%, #2C5364 100%);
        padding: 22px 28px; border-radius: 16px; color: white;
        display: flex; justify-content: space-between; align-items: center;
        box-shadow: 0 8px 24px rgba(0,0,0,0.15);
    }
    .header-box h1 { font-size: 28px; margin: 0; font-weight: 800; letter-spacing: -0.5px; }
    .header-box p { margin: 4px 0 0 0; opacity: 0.85; font-size: 14px; }
    .header-badge { background: #FFC107; color: #111; padding: 8px 14px; border-radius: 20px; font-weight: 700; font-size: 13px; text-align: center; }
    /* KPI Card */
    .kpi-card {
        background: white; padding: 18px 20px; border-radius: 14px;
        box-shadow: 0 4px 14px rgba(0,0,0,0.06); border-left: 5px solid #2C5364;
    }
    .kpi-label { font-size: 12px; color: #6B7280; font-weight: 700; letter-spacing: 1px; text-transform: uppercase; }
    .kpi-value { font-size: 32px; font-weight: 800; color: #111827; margin: 4px 0; }
    .kpi-sub { font-size: 13px; color: #6B7280; }
    .kpi-green { border-left-color: #10B981 !important; }
    .kpi-blue { border-left-color: #3B82F6 !important; }
    .kpi-red { border-left-color: #EF4444 !important; }
    .kpi-yellow { border-left-color: #F59E0B !important; }
    /* Table */
    div[data-testid="stDataFrame"] { border-radius: 12px; overflow: hidden; }
</style>
""", unsafe_allow_html=True)

# ================= DATA (Ganti dengan data kamu) =================
# Nanti kalau mau pakai Excel, tinggal ganti bagian ini
data = [
    {"No": 1, "Project": "MOLD BUMPER - AVANZA", "Customer": "TOYOTA", "Maker": "MAKER A", "Status": "CLOSE MFG", "Due Date": "2026-12-10", "Progress": 100},
    {"No": 2, "Project": "MOLD DOOR - INNOVA", "Customer": "TOYOTA", "Maker": "MAKER B", "Status": "OPEN", "Due Date": "2026-12-20", "Progress": 65},
    {"No": 3, "Project": "MOLD DASHBOARD", "Customer": "DAIHATSU", "Maker": "MAKER A", "Status": "OPEN", "Due Date": "2026-12-18", "Progress": 45},
    {"No": 4, "Project": "MOLD LAMP - BRIO", "Customer": "HONDA", "Maker": "MAKER C", "Status": "OVERDUE", "Due Date": "2026-12-05", "Progress": 80},
    {"No": 5, "Project": "MOLD GRILL - XPANDER", "Customer": "MITSUBISHI", "Maker": "MAKER B", "Status": "CLOSE MFG", "Due Date": "2026-12-08", "Progress": 100},
]
# Duplikasi biar total 30 seperti data kamu sebelumnya (contoh)
# Di data asli kamu, ganti dengan 30 baris lengkap kamu
df = pd.DataFrame(data)

# Buat data dummy sampai 30 biar KPI-nya sama seperti sebelumnya
# HAPUS bagian ini kalau data kamu sudah 30 baris
import random
while len(df) < 30:
    df = pd.concat([df, pd.DataFrame([{
        "No": len(df)+1, "Project": f"MOLD SAMPLE - {len(df)+1}", "Customer": "TOYOTA",
        "Maker": random.choice(["MAKER A","MAKER B","MAKER C"]),
        "Status": random.choice(["CLOSE MFG","CLOSE MFG","OPEN","OPEN","OVERDUE"]),
        "Due Date": "2026-12-22", "Progress": random.randint(30,100)
    }])], ignore_index=True)

# ================= HEADER =================
st.markdown(f"""
<div class="header-box">
    <div>
        <h1>🏭 MOLDSHOP MONITORING</h1>
        <p>Tooling Project Management System &nbsp;•&nbsp; PT. Your Company &nbsp;•&nbsp; Update: {datetime.now().strftime('%d %b %Y, %H:%M')}</p>
    </div>
    <div class="header-badge">● LIVE MONITORING</div>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ================= FILTER =================
col_f1, col_f2, col_f3, col_f4 = st.columns([2,2,2,1.5])
with col_f1:
    f_maker = st.multiselect("Filter Maker", options=sorted(df['Maker'].unique()), default=sorted(df['Maker'].unique()))
with col_f2:
    f_status = st.multiselect("Filter Status", options=["CLOSE MFG","OPEN","OVERDUE"], default=["CLOSE MFG","OPEN","OVERDUE"])
with col_f3:
    f_cust = st.multiselect("Filter Customer", options=sorted(df['Customer'].unique()), default=sorted(df['Customer'].unique()))
with col_f4:
    st.write(" ")
    st.write(" ")
    if st.button("🔄 Reset Filter"):
        st.rerun()

df_f = df[(df['Maker'].isin(f_maker)) & (df['Status'].isin(f_status)) & (df['Customer'].isin(f_cust))]

# ================= KPI =================
total = len(df_f)
close = len(df_f[df_f['Status']=="CLOSE MFG"])
open_p = len(df_f[df_f['Status']=="OPEN"])
over = len(df_f[df_f['Status']=="OVERDUE"])
pct_close = (close/total*100) if total else 0

k1, k2, k3, k4 = st.columns(4)
with k1:
    st.markdown(f'<div class="kpi-card kpi-blue"><div class="kpi-label">Total Project</div><div class="kpi-value">{total}</div><div class="kpi-sub">Semua project molding</div></div>', unsafe_allow_html=True)
with k2:
    st.markdown(f'<div class="kpi-card kpi-green"><div class="kpi-label">Close MFG</div><div class="kpi-value">{close} <span style="font-size:16px;color:#10B981">({pct_close:.1f}%)</span></div><div class="kpi-sub">✅ Sudah selesai produksi</div></div>', unsafe_allow_html=True)
with k3:
    st.markdown(f'<div class="kpi-card kpi-yellow"><div class="kpi-label">Open</div><div class="kpi-value">{open_p}</div><div class="kpi-sub">🔧 Masih berjalan</div></div>', unsafe_allow_html=True)
with k4:
    st.markdown(f'<div class="kpi-card kpi-red"><div class="kpi-label">Overdue</div><div class="kpi-value">{over}</div><div class="kpi-sub">⚠️ Telat dari due date</div></div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ================= CHART =================
c1, c2 = st.columns([1, 1.4])
with c1:
    st.subheader("📊 Status Project")
    fig1 = px.pie(df_f, names='Status', values='No', hole=0.55,
                  color='Status',
                  color_discrete_map={'CLOSE MFG':'#10B981','OPEN':'#3B82F6','OVERDUE':'#EF4444'})
    fig1.update_layout(showlegend=True, height=320, paper_bgcolor='white', plot_bgcolor='white')
    st.plotly_chart(fig1, use_container_width=True)

with c2:
    st.subheader("🏭 Project per Maker")
    df_maker = df_f.groupby(['Maker','Status']).size().reset_index(name='Count')
    fig2 = px.bar(df_maker, x='Maker', y='Count', color='Status', barmode='group',
                  color_discrete_map={'CLOSE MFG':'#10B981','OPEN':'#3B82F6','OVERDUE':'#EF4444'})
    fig2.update_layout(height=320, paper_bgcolor='white', plot_bgcolor='white', legend=dict(orientation="h", y=-0.15))
    st.plotly_chart(fig2, use_container_width=True)

# ================= TABLE =================
st.subheader(f"📋 Detail Project ({len(df_f)} Project)")
st.caption("Klik header kolom untuk sort. Gunakan filter di atas untuk cari project tertentu.")

def color_status(val):
    if val == "CLOSE MFG": return "background-color: #D1FAE5; color: #065F46; font-weight: 700"
    if val == "OVERDUE": return "background-color: #FEE2E2; color: #991B1B; font-weight: 700"
    if val == "OPEN": return "background-color: #DBEAFE; color: #1E40AF; font-weight: 700"
    return ""

st.dataframe(
    df_f.style.map(color_status, subset=['Status']),
    use_container_width=True,
    hide_index=True,
    column_config={
        "Progress": st.column_config.ProgressColumn("Progress", format="%d%%", min_value=0, max_value=100),
        "Due Date": st.column_config.TextColumn("Due Date"),
    }
)

# Download
csv = df_f.to_csv(index=False).encode('utf-8')
st.download_button("📥 Download Data ke Excel (CSV)", data=csv, file_name="moldshop_monitoring.csv", mime="text/csv")

st.markdown("---")
st.caption("© 2026 Moldshop Monitoring • Dibuat untuk PT. Your Company • Data update otomatis dari GitHub")
