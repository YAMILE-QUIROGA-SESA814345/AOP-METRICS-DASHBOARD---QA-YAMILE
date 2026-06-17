import streamlit as st
import pandas as pd

st.set_page_config(page_title="KPI Dashboard", layout="wide")

# ── AUTENTICACIÓN ─────────────────────────────────────────────────────────────
PASSWORD = "KPI2026"   # ← cambia esto

def check_password():
    if st.session_state.get("_auth"):
        return True
    st.markdown(
        """
        <style>
        .auth-box { max-width:360px; margin:15vh auto; text-align:center; }
        .auth-box h2 { color:#f1f5f9; margin-bottom:0.5rem; }
        .auth-box p  { color:#94a3b8; font-size:0.85rem; margin-bottom:1.5rem; }
        </style>
        <div class="auth-box">
          <h2>🔒 KPI Dashboard</h2>
          <p>Ingresa la contraseña para continuar</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    col = st.columns([1, 2, 1])[1]
    with col:
        pwd = st.text_input("Contraseña", type="password", label_visibility="collapsed",
                            placeholder="Contraseña")
        if st.button("Entrar", use_container_width=True):
            if pwd == PASSWORD:
                st.session_state["_auth"] = True
                st.rerun()
            else:
                st.error("Contraseña incorrecta")
    return False

if not check_password():
    st.stop()
# ─────────────────────────────────────────────────────────────────────────────

# ── TABLA DETALLE (por Assignment Group) ──────────────────────────────────────
detail_raw = """Month\tAssignment Group - COE Level\tINC SLA\tSR SLA\tReopen %\tINC Backlog %\tSR Backlog %\tINC EUNSS\tINC Response Rate\tSR EUNSS\tSR Response Rate\tINC EPT\tSR EPT\tTotal Net U
Jan-26\tDCR CoE\t96.82%\t98.61%\t2.53%\t4.81%\t0.29%\t83.33%\t11.39%\t98.18%\t19.10%\t2.83\t1.53\t78.25%
Jan-26\tFinance Delivery CoE\t94.74%\t96.30%\t0.00%\t4.55%\t0.00%\t100.00%\t31.58%\t100.00%\t25.93%\t1.32\t1.00\t73.71%
Jan-26\tGlobal ERP CoE\t92.80%\t97.12%\t0.64%\t4.91%\t1.69%\t97.03%\t21.40%\t87.50%\t15.24%\t3.17\t3.37\t83.72%
Jan-26\tGlobal Supply Chain CoE\t99.23%\t99.59%\t0.00%\t0.36%\t0.00%\t92.98%\t21.84%\t100.00%\t14.23%\t2.07\t0.40\t82.26%
Jan-26\tHR Application CoE\t100.00%\t100.00%\t0.00%\t0.00%\t0.00%\t100.00%\t87.50%\t100.00%\t66.67%\t1.81\t0.93\t82.54%
Jan-26\tOracle CoE\t100.00%\t100.00%\t0.00%\t2.26%\t0.00%\t100.00%\t27.64%\t100.00%\t50.00%\t3.28\t3.00\t84.26%
Jan-26\tTitan CoE\t96.90%\t100.00%\t0.28%\t2.45%\t0.00%\t98.63%\t20.56%\t100.00%\t20.00%\t3.46\t7.20\t85.37%
Feb-26\tDCR CoE\t95.56%\t98.08%\t0.56%\t6.19%\t0.30%\t88.24%\t18.89%\t83.33%\t13.46%\t2.45\t1.27\t81.54%
Feb-26\tFinance Delivery CoE\t83.33%\t97.22%\t0.00%\t6.25%\t0.00%\t100.00%\t16.67%\t100.00%\t30.56%\t2.25\t1.17\t74.12%
Feb-26\tGlobal ERP CoE\t95.57%\t94.34%\t0.23%\t6.87%\t0.00%\t96.08%\t23.61%\t94.74%\t17.92%\t2.73\t3.01\t84.07%
Feb-26\tGlobal Supply Chain CoE\t100.00%\t100.00%\t0.00%\t1.26%\t0.00%\t98.31%\t19.47%\t91.11%\t18.15%\t1.90\t0.47\t88.22%
Feb-26\tHR Application CoE\t100.00%\t100.00%\t0.00%\t0.00%\t0.00%\t100.00%\t57.14%\t100.00%\t114.29%\t1.67\t1.74\t89.25%
Feb-26\tOracle CoE\t100.00%\t100.00%\t0.00%\t2.97%\t0.00%\t100.00%\t29.67%\t100.00%\t50.00%\t3.74\t2.88\t83.59%
Feb-26\tTitan CoE\t97.71%\t96.30%\t0.57%\t2.92%\t0.00%\t94.44%\t25.50%\t100.00%\t51.85%\t3.22\t2.81\t95.17%
Mar-26\tDCR CoE\t94.53%\t97.81%\t1.99%\t12.62%\t0.82%\t80.65%\t15.42%\t94.34%\t14.52%\t2.64\t1.18\t86.37%
Mar-26\tFinance Delivery CoE\t100.00%\t100.00%\t0.00%\t0.00%\t0.00%\t100.00%\t20.00%\t100.00%\t33.33%\t2.43\t0.88\t73.86%
Mar-26\tGlobal ERP CoE\t95.85%\t96.34%\t1.78%\t3.81%\t2.33%\t97.35%\t29.84%\t96.88%\t39.02%\t3.40\t3.59\t88.44%
Mar-26\tGlobal Supply Chain CoE\t98.29%\t100.00%\t0.68%\t1.01%\t0.00%\t91.11%\t15.36%\t100.00%\t19.70%\t2.03\t0.46\t88.23%
Mar-26\tHR Application CoE\t100.00%\t100.00%\t0.00%\t0.00%\t0.00%\t100.00%\t71.43%\t100.00%\t100.00%\t1.21\t0.72\t85.81%
Mar-26\tOracle CoE\t99.19%\t100.00%\t0.81%\t0.00%\t0.00%\t94.74%\t30.65%\t100.00%\t50.00%\t3.00\t2.50\t83.92%
Mar-26\tTitan CoE\t96.67%\t100.00%\t0.48%\t1.47%\t4.55%\t78.33%\t28.57%\t100.00%\t22.22%\t2.87\t3.00\t88.77%
Apr-26\tDCR CoE\t92.27%\t97.28%\t1.10%\t14.67%\t1.10%\t96.00%\t13.81%\t86.49%\t10.08%\t3.01\t1.14\t81.93%
Apr-26\tEnterprise Integration CoE\t100.00%\t100.00%\t0.00%\t0.00%\t0.00%\t100.00%\t50.00%\t100.00%\t7.14%\t3.50\t4.64\t80.63%
Apr-26\tFinance Delivery CoE\t97.37%\t100.00%\t0.00%\t18.60%\t0.00%\t100.00%\t10.53%\t100.00%\t20.00%\t2.03\t1.40\t83.18%
Apr-26\tGlobal Supply Chain CoE\t98.42%\t100.00%\t0.40%\t3.28%\t0.00%\t95.00%\t15.81%\t93.75%\t18.60%\t2.31\t1.87\t80.99%
Apr-26\tHR Application CoE\t100.00%\t100.00%\t0.00%\t0.00%\t0.00%\t100.00%\t57.89%\t100.00%\t90.48%\t0.66\t0.66\t85.63%
Apr-26\tOracle CoE\t99.01%\t100.00%\t0.00%\t2.78%\t0.00%\t100.00%\t21.78%\t100.00%\t25.00%\t3.01\t2.00\t80.43%
Apr-26\tTitan CoE\t94.04%\t88.89%\t0.66%\t4.32%\t0.00%\t76.47%\t33.77%\t100.00%\t18.52%\t3.35\t2.74\t86.15%
Apr-26\tGlobal ERP CoE\t94.48%\t97.01%\t0.48%\t5.82%\t0.00%\t94.32%\t21.10%\t100.00%\t29.85%\t3.62\t4.31\t77.70%
Apr-26\tAccess Management & Security CoE\t100.00%\t100.00%\t0.00%\t0.00%\t0.00%\t0.00%\t0.00%\t100.00%\t13.89%\t31.00\t1.72\t65.78%
May-26\tDCR CoE\t85.26%\t96.12%\t2.11%\t8.56%\t0.00%\t86.21%\t15.26%\t97.87%\t12.98%\t2.57\t1.05\t87.19%
May-26\tEnterprise Integration CoE\t50.00%\t100.00%\t0.00%\t0.00%\t0.00%\t0.00%\t0.00%\t100.00%\t20.00%\t2.63\t3.33\t79.92%
May-26\tFinance Delivery CoE\t73.91%\t100.00%\t4.35%\t14.29%\t0.00%\t50.00%\t17.39%\t87.50%\t20.00%\t4.13\t2.14\t87.29%
May-26\tGlobal Supply Chain CoE\t99.49%\t100.00%\t1.01%\t2.94%\t0.00%\t95.83%\t24.24%\t94.12%\t23.94%\t2.43\t1.64\t78.20%
May-26\tHR Application CoE\t100.00%\t100.00%\t0.00%\t0.00%\t0.00%\t90.91%\t78.57%\t100.00%\t76.67%\t0.50\t0.30\t75.44%
May-26\tOracle CoE\t97.35%\t100.00%\t0.00%\t1.89%\t0.00%\t100.00%\t22.12%\t100.00%\t50.00%\t2.65\t1.50\t80.31%
May-26\tTitan CoE\t91.88%\t80.77%\t0.74%\t5.32%\t0.00%\t91.67%\t26.57%\t100.00%\t23.08%\t3.97\t2.96\t83.69%
May-26\tGlobal ERP CoE\t93.29%\t92.94%\t0.99%\t3.36%\t0.00%\t94.21%\t23.87%\t100.00%\t22.35%\t3.36\t3.41\t80.79%
May-26\tAccess Management & Security CoE\t66.67%\t94.12%\t0.00%\t50.00%\t0.00%\t100.00%\t33.33%\t94.44%\t21.18%\t1.33\t0.65\t51.57%"""

# ── TABLA GRAND TOTAL (resumen mensual) ───────────────────────────────────────
tabla1_raw = [
    {"Month": "Jan-26", "INC SLA": "97.21%", "SR SLA": "98.80%", "Reopen %": "0.49%",
     "INC Backlog %": "2.76%", "SR Backlog %": "0.28%", "INC EUNSS": "96.00%",
     "INC Response Rate": "31.70%", "SR EUNSS": "97.95%", "SR Response Rate": "30.17%",
     "INC EPT": "2.56", "SR EPT": "2.49", "Total Net U": "81.44%"},
    {"Month": "Feb-26", "INC SLA": "97.18%", "SR SLA": "98.19%", "Reopen %": "0.29%",
     "INC Backlog %": "4.21%", "SR Backlog %": "0.12%", "INC EUNSS": "95.63%",
     "INC Response Rate": "22.99%", "SR EUNSS": "89.40%", "SR Response Rate": "19.56%",
     "INC EPT": "2.73", "SR EPT": "1.55", "Total Net U": "85.28%"},
    {"Month": "Mar-26", "INC SLA": "96.68%", "SR SLA": "98.77%", "Reopen %": "1.15%",
     "INC Backlog %": "3.47%", "SR Backlog %": "0.66%", "INC EUNSS": "89.31%",
     "INC Response Rate": "25.05%", "SR EUNSS": "97.79%", "SR Response Rate": "20.29%",
     "INC EPT": "2.85", "SR EPT": "1.10", "Total Net U": "86.75%"},
    {"Month": "Apr-26", "INC SLA": "97.29%", "SR SLA": "98.13%", "Reopen %": "0.53%",
     "INC Backlog %": "5.50%", "SR Backlog %": "0.12%", "INC EUNSS": "84.64%",
     "INC Response Rate": "24.97%", "SR EUNSS": "97.80%", "SR Response Rate": "25.95%",
     "INC EPT": "5.83", "SR EPT": "2.28", "Total Net U": "80.71%"},
    {"Month": "May-26", "INC SLA": "92.68%", "SR SLA": "96.00%", "Reopen %": "1.06%",
     "INC Backlog %": "4.53%", "SR Backlog %": "0.00%", "INC EUNSS": "78.76%",
     "INC Response Rate": "23.62%", "SR EUNSS": "97.22%", "SR Response Rate": "19.17%",
     "INC EPT": "2.61", "SR EPT": "1.76", "Total Net U": "81.78%"},
]

tabla2_raw = [
    {"Month": "Jan-26", "KPI": "INC SLA",          "Compliance": "7/7"},
    {"Month": "Jan-26", "KPI": "SR SLA",            "Compliance": "7/7"},
    {"Month": "Jan-26", "KPI": "Reopen %",          "Compliance": "6/7"},
    {"Month": "Jan-26", "KPI": "INC Backlog %",     "Compliance": "7/7"},
    {"Month": "Jan-26", "KPI": "SR Backlog %",      "Compliance": "7/7"},
    {"Month": "Jan-26", "KPI": "INC EUNSS",         "Compliance": "6/7"},
    {"Month": "Jan-26", "KPI": "INC Response Rate", "Compliance": "6/7"},
    {"Month": "Jan-26", "KPI": "SR EUNSS",          "Compliance": "7/7"},
    {"Month": "Jan-26", "KPI": "SR Response Rate",  "Compliance": "7/7"},
    {"Month": "Jan-26", "KPI": "INC EPT",           "Compliance": "7/7"},
    {"Month": "Jan-26", "KPI": "SR EPT",            "Compliance": "6/7"},
    {"Month": "Jan-26", "KPI": "Total Net U",       "Compliance": "4/7"},
    {"Month": "Feb-26", "KPI": "INC SLA",          "Compliance": "6/7"},
    {"Month": "Feb-26", "KPI": "SR SLA",            "Compliance": "7/7"},
    {"Month": "Feb-26", "KPI": "Reopen %",          "Compliance": "7/7"},
    {"Month": "Feb-26", "KPI": "INC Backlog %",     "Compliance": "4/7"},
    {"Month": "Feb-26", "KPI": "SR Backlog %",      "Compliance": "7/7"},
    {"Month": "Feb-26", "KPI": "INC EUNSS",         "Compliance": "7/7"},
    {"Month": "Feb-26", "KPI": "INC Response Rate", "Compliance": "7/7"},
    {"Month": "Feb-26", "KPI": "SR EUNSS",          "Compliance": "6/7"},
    {"Month": "Feb-26", "KPI": "SR Response Rate",  "Compliance": "7/7"},
    {"Month": "Feb-26", "KPI": "INC EPT",           "Compliance": "7/7"},
    {"Month": "Feb-26", "KPI": "SR EPT",            "Compliance": "7/7"},
    {"Month": "Feb-26", "KPI": "Total Net U",       "Compliance": "3/7"},
    {"Month": "Mar-26", "KPI": "INC SLA",          "Compliance": "7/7"},
    {"Month": "Mar-26", "KPI": "SR SLA",            "Compliance": "6/7"},
    {"Month": "Mar-26", "KPI": "Reopen %",          "Compliance": "6/7"},
    {"Month": "Mar-26", "KPI": "INC Backlog %",     "Compliance": "6/7"},
    {"Month": "Mar-26", "KPI": "SR Backlog %",      "Compliance": "7/7"},
    {"Month": "Mar-26", "KPI": "INC EUNSS",         "Compliance": "5/7"},
    {"Month": "Mar-26", "KPI": "INC Response Rate", "Compliance": "7/7"},
    {"Month": "Mar-26", "KPI": "SR EUNSS",          "Compliance": "7/7"},
    {"Month": "Mar-26", "KPI": "SR Response Rate",  "Compliance": "7/7"},
    {"Month": "Mar-26", "KPI": "INC EPT",           "Compliance": "7/7"},
    {"Month": "Mar-26", "KPI": "SR EPT",            "Compliance": "7/7"},
    {"Month": "Mar-26", "KPI": "Total Net U",       "Compliance": "1/7"},
    {"Month": "Apr-26", "KPI": "INC SLA",          "Compliance": "9/9"},
    {"Month": "Apr-26", "KPI": "SR SLA",            "Compliance": "8/9"},
    {"Month": "Apr-26", "KPI": "Reopen %",          "Compliance": "9/9"},
    {"Month": "Apr-26", "KPI": "INC Backlog %",     "Compliance": "6/9"},
    {"Month": "Apr-26", "KPI": "SR Backlog %",      "Compliance": "9/9"},
    {"Month": "Apr-26", "KPI": "INC EUNSS",         "Compliance": "8/9"},
    {"Month": "Apr-26", "KPI": "INC Response Rate", "Compliance": "7/9"},
    {"Month": "Apr-26", "KPI": "SR EUNSS",          "Compliance": "9/9"},
    {"Month": "Apr-26", "KPI": "SR Response Rate",  "Compliance": "7/9"},
    {"Month": "Apr-26", "KPI": "INC EPT",           "Compliance": "8/9"},
    {"Month": "Apr-26", "KPI": "SR EPT",            "Compliance": "7/9"},
    {"Month": "Apr-26", "KPI": "Total Net U",       "Compliance": "5/9"},
    {"Month": "May-26", "KPI": "INC SLA",          "Compliance": "5/9"},
    {"Month": "May-26", "KPI": "SR SLA",            "Compliance": "8/9"},
    {"Month": "May-26", "KPI": "Reopen %",          "Compliance": "7/9"},
    {"Month": "May-26", "KPI": "INC Backlog %",     "Compliance": "5/9"},
    {"Month": "May-26", "KPI": "SR Backlog %",      "Compliance": "9/9"},
    {"Month": "May-26", "KPI": "INC EUNSS",         "Compliance": "8/9"},
    {"Month": "May-26", "KPI": "INC Response Rate", "Compliance": "8/9"},
    {"Month": "May-26", "KPI": "SR EUNSS",          "Compliance": "9/9"},
    {"Month": "May-26", "KPI": "SR Response Rate",  "Compliance": "9/9"},
    {"Month": "May-26", "KPI": "INC EPT",           "Compliance": "8/9"},
    {"Month": "May-26", "KPI": "SR EPT",            "Compliance": "9/9"},
    {"Month": "May-26", "KPI": "Total Net U",       "Compliance": "3/9"},
]

KPI_ORDER = [
    "INC SLA", "SR SLA", "Reopen %", "INC Backlog %",
    "SR Backlog %", "INC EUNSS", "INC Response Rate",
    "SR EUNSS", "SR Response Rate", "INC EPT", "SR EPT", "Total Net U",
]

GREEN  = "#16a34a"
YELLOW = "#ca8a04"
RED    = "#dc2626"
GRAY   = "#6b7280"

def kpi_color(kpi: str, value: str) -> str:
    try:
        v = float(value.replace("%", "").strip())
    except Exception:
        return GRAY
    if kpi in ("INC SLA", "SR SLA"):
        return GREEN if v >= 90 else RED
    elif kpi == "Reopen %":
        return GREEN if v <= 1.5 else RED
    elif kpi in ("INC Backlog %", "SR Backlog %"):
        return GREEN if v <= 5 else RED
    elif kpi in ("INC EUNSS", "SR EUNSS"):
        return GREEN if v >= 85 else RED
    elif kpi in ("INC Response Rate", "SR Response Rate"):
        return GREEN if v >= 12 else RED
    elif kpi in ("INC EPT", "SR EPT"):
        return GREEN if v <= 4 else RED
    elif kpi == "Total Net U":
        if v > 85:
            return RED
        elif v >= 80:
            return GREEN
        else:
            return YELLOW
    return GRAY

def render_card(kpi: str, value: str, comp: str):
    color = kpi_color(kpi, value)
    return (
        '<div style="border:2px solid #334155;border-radius:12px;padding:18px 14px 14px 14px;'
        'background:#1e293b;min-height:130px;display:flex;flex-direction:column;justify-content:space-between;">'
        f'<div style="font-size:0.78rem;color:#94a3b8;font-weight:600;letter-spacing:0.05em;margin-bottom:6px;">{kpi}</div>'
        f'<div style="font-size:1.65rem;color:{color};font-weight:700;line-height:1.1;">{value}</div>'
        f'<div style="margin-top:10px;display:inline-block;background:#33415533;border-radius:6px;'
        f'padding:3px 8px;font-size:0.82rem;font-weight:600;color:#94a3b8;">{comp}</div>'
        '</div>'
    )

# ── PARSE DATA ────────────────────────────────────────────────────────────────
import io
df_detail = pd.read_csv(io.StringIO(detail_raw), sep="\t")
df_detail.columns = [c.strip() for c in df_detail.columns]
df1 = pd.DataFrame(tabla1_raw).set_index("Month")
df2 = pd.DataFrame(tabla2_raw)
compliance_pivot = df2.pivot(index="Month", columns="KPI", values="Compliance")

MONTHS_ORDER = ["Jan-26", "Feb-26", "Mar-26", "Apr-26", "May-26"]

# ── UI ────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
  [data-testid="stAppViewContainer"] { background: #0f172a; }
  [data-testid="stHeader"] { background: transparent; }
  section[data-testid="stSidebar"] { background: #1e293b; }
  h1,h2,h3,label,.stSelectbox label,.stTabs [data-baseweb="tab"] { color: #f1f5f9 !important; }
  .stTabs [data-baseweb="tab-list"] { background: #1e293b; border-radius: 8px; }
  .stTabs [aria-selected="true"] { background: #334155 !important; }
  table { border-collapse: collapse; width: 100%; }
  th { background: #1e293b; color: #94a3b8; font-size: 0.78rem; padding: 8px 12px; text-align: center; position: sticky; top: 0; }
  td { padding: 8px 12px; text-align: center; font-size: 0.85rem; font-weight: 600; border-bottom: 1px solid #1e293b; }
  tr:hover td { background: #1e293b55; }
</style>
""", unsafe_allow_html=True)

st.markdown("## 📊 KPI Dashboard — COE Level")
st.markdown("---")

# ══════════════════════════════════════════════════════════════════════════════
# SECCIÓN 1 — tarjetitas por mes
# ══════════════════════════════════════════════════════════════════════════════
months = list(df1.index)
selected = st.selectbox("Selecciona el mes", months, index=len(months) - 1, key="tab1_month")
st.markdown(f"### {selected}")
row = df1.loc[selected]
comp_row = compliance_pivot.loc[selected] if selected in compliance_pivot.index else {}
cols = st.columns(4)
for i, kpi in enumerate(KPI_ORDER):
    value = row.get(kpi, "N/A")
    comp = comp_row.get(kpi, "N/A") if hasattr(comp_row, "get") else "N/A"
    with cols[i % 4]:
        st.markdown(render_card(kpi, value, comp), unsafe_allow_html=True)
        st.markdown("<div style='margin-bottom:12px'></div>", unsafe_allow_html=True)

st.markdown("---")

# ══════════════════════════════════════════════════════════════════════════════
# SECCIÓN 2 — tabla transpuesta: filas=Assignment Groups, columnas=Meses
# ══════════════════════════════════════════════════════════════════════════════
selected_kpi = st.selectbox("Selecciona el KPI", KPI_ORDER, key="tab2_kpi")

coe_col = "Assignment Group - COE Level"
months_available = [m for m in MONTHS_ORDER if m in df_detail["Month"].unique()]
all_groups = sorted(df_detail[coe_col].unique())

header_cells = "".join(f"<th>{m}</th>" for m in months_available)
header_row = f"<tr><th style='text-align:left;'>Assignment Group</th>{header_cells}</tr>"

body_rows = ""
for group in all_groups:
    cells = f'<td style="text-align:left;color:#e2e8f0;background:#1e293b;">{group}</td>'
    for month in months_available:
        subset = df_detail[(df_detail["Month"] == month) & (df_detail[coe_col] == group)]
        if subset.empty:
            cells += '<td style="color:#475569;">—</td>'
        else:
            raw_val = str(subset.iloc[0][selected_kpi])
            color = kpi_color(selected_kpi, raw_val)
            cells += f'<td style="color:{color};">{raw_val}</td>'
    body_rows += f"<tr>{cells}</tr>"

gt_cells = '<td style="text-align:left;color:#f8fafc;background:#0f172a;font-weight:700;">Grand Total</td>'
for month in months_available:
    if month in df1.index:
        raw_val = str(df1.loc[month, selected_kpi])
        color = kpi_color(selected_kpi, raw_val)
        gt_cells += f'<td style="color:{color};background:#0f172a;font-weight:700;">{raw_val}</td>'
    else:
        gt_cells += '<td style="color:#475569;background:#0f172a;">—</td>'
body_rows += f"<tr>{gt_cells}</tr>"

table_html = (
    '<div style="overflow-x:auto;background:#0f172a;border-radius:12px;padding:16px;">'
    f'<table><thead>{header_row}</thead><tbody>{body_rows}</tbody></table>'
    '</div>'
)
st.markdown(f"#### {selected_kpi} — por Assignment Group", unsafe_allow_html=True)
st.markdown(table_html, unsafe_allow_html=True)

st.markdown("---")
st.markdown(
    "<p style='color:#475569;font-size:0.75rem;'>🟢 Verde = dentro de umbral · 🟡 Amarillo = zona de alerta · 🔴 Rojo = fuera de umbral</p>",
    unsafe_allow_html=True,
)

# ══════════════════════════════════════════════════════════════════════════════
# SECCIÓN 3 — Gráficas de tendencia Grand Total
# ══════════════════════════════════════════════════════════════════════════════
import plotly.graph_objects as go

st.markdown("---")
st.markdown("### 📈 Tendencia Grand Total por KPI")

MONTHS_LABEL = ["JAN", "FEB", "MAR", "APR", "MAY"]

def get_series(col):
    vals = []
    for m in ["Jan-26","Feb-26","Mar-26","Apr-26","May-26"]:
        raw = df1.loc[m, col] if m in df1.index else None
        if raw is None:
            vals.append(None)
        else:
            try:
                vals.append(float(str(raw).replace("%","").strip()))
            except:
                vals.append(None)
    return vals

COLOR_INC   = "#ef4444"   # rojo
COLOR_SR    = "#3b82f6"   # azul
COLOR_LIMIT = "#22c55e"   # verde

CAT_COLORS = {
    "Reliability":    "#1d4ed8",
    "Efficiency":     "#0f766e",
    "Control":        "#92400e",
    "Customer Focus": "#6b21a8",
}

def chart_header(title, category):
    """Render category pill + title above the chart using st.markdown."""
    cat_color = CAT_COLORS.get(category, "#334155")
    st.markdown(
        f'''<div style="margin-bottom:4px;">
          <span style="background:{cat_color};color:white;font-size:0.72rem;
            font-weight:700;padding:2px 8px;border-radius:4px;">{category}</span>
        </div>
        <div style="color:#f1f5f9;font-size:0.85rem;font-weight:600;margin-bottom:2px;">{title}</div>''',
        unsafe_allow_html=True,
    )

def make_chart(series_list, limit_val, y_format="pct"):
    fig = go.Figure()

    positions = ["top center", "bottom center"]
    for idx, (name, color, vals) in enumerate(series_list):
        pos = positions[idx % 2]
        fig.add_trace(go.Scatter(
            x=MONTHS_LABEL, y=vals, mode="lines+markers+text",
            name=name, line=dict(color=color, width=2),
            marker=dict(size=5),
            text=[f"{v:.2f}" if v is not None else "" for v in vals],
            textposition=pos,
            textfont=dict(size=8, color=color),
            cliponaxis=False,
        ))

    limit_arr = [limit_val] * len(MONTHS_LABEL)
    fig.add_trace(go.Scatter(
        x=MONTHS_LABEL, y=limit_arr, mode="lines",
        name="LIMIT", line=dict(color=COLOR_LIMIT, width=1.5, dash="dash"),
        hoverinfo="skip",
    ))

    fig.update_layout(
        paper_bgcolor="#1e293b",
        plot_bgcolor="#1e293b",
        font=dict(color="#94a3b8", size=10),
        legend=dict(
            orientation="h", yanchor="bottom", y=-0.38, xanchor="center", x=0.5,
            font=dict(size=8), bgcolor="rgba(0,0,0,0)",
        ),
        margin=dict(l=35, r=15, t=10, b=65),
        height=260,
        xaxis=dict(showgrid=False, color="#64748b"),
        yaxis=dict(showgrid=True, gridcolor="#334155", color="#64748b", automargin=True),
    )
    return fig

# ─── ROW 1 ───────────────────────────────────────────────────────────────────
c1, c2, c3 = st.columns(3)

with c1:
    inc_sla = get_series("INC SLA")
    sr_sla  = get_series("SR SLA")
    chart_header("Service Level Agreement SLA ≥ 90%", "Reliability")
    fig = make_chart([("INC", COLOR_INC, inc_sla), ("SR", COLOR_SR, sr_sla)], limit_val=90)
    st.plotly_chart(fig, width='stretch', config={"displayModeBar": False})

with c2:
    inc_ept = get_series("INC EPT")
    sr_ept  = get_series("SR EPT")
    chart_header("EPT ≤ 4 hrs", "Efficiency")
    fig = make_chart([("INC", COLOR_INC, inc_ept), ("SR", COLOR_SR, sr_ept)], limit_val=4, y_format="hrs")
    st.plotly_chart(fig, width='stretch', config={"displayModeBar": False})

with c3:
    reopen = get_series("Reopen %")
    chart_header("Reopened ≤ 1.5%", "Control")
    fig = make_chart([("INC", COLOR_INC, reopen)], limit_val=1.5)
    st.plotly_chart(fig, width='stretch', config={"displayModeBar": False})

# ─── ROW 2 ───────────────────────────────────────────────────────────────────
c4, c5, c6 = st.columns(3)

with c4:
    inc_bl = get_series("INC Backlog %")
    sr_bl  = get_series("SR Backlog %")
    chart_header("Backlog ≤ 5%", "Control")
    fig = make_chart([("INC", COLOR_INC, inc_bl), ("SR", COLOR_SR, sr_bl)], limit_val=5)
    st.plotly_chart(fig, width='stretch', config={"displayModeBar": False})

with c5:
    inc_eu = get_series("INC EUNSS")
    sr_eu  = get_series("SR EUNSS")
    chart_header("EUNSS ≥ 85%", "Customer Focus")
    fig = make_chart([("INC", COLOR_INC, inc_eu), ("SR", COLOR_SR, sr_eu)], limit_val=85)
    st.plotly_chart(fig, width='stretch', config={"displayModeBar": False})

with c6:
    inc_rr = get_series("INC Response Rate")
    sr_rr  = get_series("SR Response Rate")
    chart_header("Survey Response ≥ 12%", "Customer Focus")
    fig = make_chart([("INC", COLOR_INC, inc_rr), ("SR", COLOR_SR, sr_rr)], limit_val=12)
    st.plotly_chart(fig, width='stretch', config={"displayModeBar": False})