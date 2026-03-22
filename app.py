import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from collections import Counter
import os

st.set_page_config(page_title="Professor Assignment — SAA Results", page_icon="🎓", layout="wide")

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Inter:wght@300;400;500;600&display=swap');

    html, body,
    [data-testid="stAppViewContainer"],
    [data-testid="stApp"],
    .main, section.main,
    [data-testid="stVerticalBlock"] {
        background-color: #F5F0E8 !important;
        font-family: 'Inter', sans-serif !important;
        color: #2C2C2C !important;
    }
    [data-testid="stHeader"]  { background-color: #F5F0E8 !important; box-shadow: none !important; }
    [data-testid="stSidebar"] { background-color: #EDE8DF !important; }
    .block-container { padding-top: 2.5rem !important; max-width: 1200px; }

    /* ── Titles ── */
    .main-title {
        font-family: 'Playfair Display', serif;
        font-size: 2rem; font-weight: 700; color: #2C2C2C;
        margin-bottom: 0.1rem; letter-spacing: -0.3px;
    }
    .subtitle {
        font-family: 'Inter', sans-serif;
        font-size: 0.82rem; color: #8A8070; letter-spacing: 0.4px;
        margin-bottom: 1.8rem;
    }

    /* ── KPI cards ── */
    .kpi-card {
        background: #FDFAF4; border: 1px solid #D9D2C5;
        border-radius: 10px; padding: 16px 20px; margin-bottom: 4px;
    }
    .kpi-label {
        font-size: 0.65rem; font-weight: 600; text-transform: uppercase;
        letter-spacing: 1.2px; color: #9A8F7E; margin-bottom: 5px;
    }
    .kpi-value {
        font-family: 'Playfair Display', serif;
        font-size: 1.8rem; font-weight: 700; color: #2C2C2C; line-height: 1;
    }
    .kpi-value.green { color: #3A7D44; }

    /* ── Section headers ── */
    .section-header {
        font-family: 'Playfair Display', serif;
        font-size: 1rem; font-weight: 600; color: #2C2C2C;
        border-bottom: 1px solid #C8BFB0;
        padding-bottom: 6px; margin: 20px 0 14px 0;
    }
    .trim-header {
        font-family: 'Playfair Display', serif;
        font-size: 0.95rem; font-weight: 600; color: #5C4F3A;
        margin: 16px 0 8px 0;
    }

    /* ── Tabs ── */
    .stTabs [data-baseweb="tab-list"] {
        background: transparent !important;
        border-bottom: 1.5px solid #C8BFB0 !important; gap: 0 !important;
    }
    .stTabs [data-baseweb="tab"] {
        background: transparent !important; color: #8A8070 !important;
        font-family: 'Inter', sans-serif !important; font-size: 0.83rem !important;
        font-weight: 500 !important; padding: 10px 22px !important;
        border: none !important; border-bottom: 2px solid transparent !important;
        margin-bottom: -2px !important; border-radius: 0 !important;
    }
    .stTabs [aria-selected="true"] {
        color: #2C2C2C !important; font-weight: 600 !important;
        border-bottom: 2px solid #5C4F3A !important; background: transparent !important;
    }

    /* ── HTML tables ── */
    .custom-table {
        width: 100%; border-collapse: collapse;
        font-family: 'Inter', sans-serif; font-size: 0.8rem;
        border: 1px solid #D9D2C5; border-radius: 8px;
        overflow: hidden; background: #FDFAF4;
    }
    .custom-table thead tr th {
        background-color: #EDE8DF; color: #5C4F3A;
        font-weight: 600; font-size: 0.7rem;
        text-transform: uppercase; letter-spacing: 0.8px;
        padding: 10px 14px; border-bottom: 1.5px solid #C8BFB0;
        text-align: left;
    }
    .custom-table tbody tr td {
        padding: 8px 14px; color: #2C2C2C;
        border-bottom: 1px solid #EDE8DF;
    }
    .custom-table tbody tr:last-child td { border-bottom: none; }
    .custom-table tbody tr:hover td { background-color: #F0EBE0 !important; }
    .custom-table .ext-row td { color: #9A8F7E; font-style: italic; }
    .custom-table .pref-5 td  { background-color: #EAF4EC; }
    .custom-table .pref-4 td  { background-color: #F2F8F3; }
    .custom-table .pref-3 td  { background-color: #FEFCE8; }
    .custom-table .pref-1 td  { background-color: #FDF0EF; }
    .badge {
        display: inline-block; padding: 2px 8px; border-radius: 20px;
        font-size: 0.72rem; font-weight: 600; letter-spacing: 0.3px;
    }
    .badge-int { background:#D6EDD9; color:#2A6035; }
    .badge-ext { background:#E8E4DC; color:#7A7060; }

    /* ── Expanders ── */
    [data-testid="stExpander"] {
        background: #FDFAF4 !important; border: 1px solid #D9D2C5 !important;
        border-radius: 8px !important; margin-bottom: 6px !important;
    }
    [data-testid="stExpander"] > div > div > div > div {
        background: #FDFAF4 !important;
    }
    details summary {
        font-family: 'Inter', sans-serif !important; font-size: 0.85rem !important;
        font-weight: 500 !important; color: #2C2C2C !important; padding: 2px 0 !important;
    }

    /* ── Multiselect ── */
    [data-testid="stMultiSelect"] > div > div {
        background: #FDFAF4 !important; border-color: #C8BFB0 !important;
        border-radius: 6px !important;
    }
    .stMultiSelect [data-baseweb="tag"] {
        background-color: #D9D2C5 !important; color: #2C2C2C !important;
        border-radius: 4px !important; font-size: 0.78rem !important;
    }
    label, [data-testid="stWidgetLabel"] p {
        font-size: 0.72rem !important; font-weight: 600 !important;
        text-transform: uppercase !important; letter-spacing: 0.8px !important;
        color: #8A8070 !important;
    }

    /* ── Info box ── */
    .info-box {
        background: #FDFAF4; border-left: 3px solid #C8BFB0;
        border-radius: 0 6px 6px 0; padding: 9px 14px;
        font-size: 0.8rem; color: #5C4F3A; margin: 8px 0;
    }

    /* ── Stable pills ── */
    .stable-pill {
        display: inline-block; background: #EDE8DF; border: 1px solid #C8BFB0;
        border-radius: 20px; padding: 3px 10px; font-size: 0.76rem;
        color: #5C4F3A; margin: 2px 3px;
    }
    .stable-pct { font-weight: 700; color: #3A7D44; }

    hr { border: none; border-top: 1px solid #D9D2C5; margin: 1rem 0; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────
def df_to_html(df, assignment=False):
    """Render a DataFrame as a styled HTML table."""
    rows_html = ""
    for _, row in df.iterrows():
        if assignment:
            t = str(row.get("Type",""))
            pref = row.get("Pref.", "—")
            try: pref_int = int(pref)
            except: pref_int = -1
            if t == "EXTERNAL":
                row_class = "ext-row"
            elif pref_int == 5: row_class = "pref-5"
            elif pref_int == 4: row_class = "pref-4"
            elif pref_int == 3: row_class = "pref-3"
            elif pref_int <= 1 and pref_int >= 0: row_class = "pref-1"
            else: row_class = ""
        else:
            row_class = ""

        cells = ""
        for col, val in row.items():
            if col == "Professor" and assignment:
                if str(val) == "EXT":
                    cell_val = f'<span class="badge badge-ext">EXT</span>'
                else:
                    cell_val = f'<span class="badge badge-int">{val}</span>'
            elif col == "Type" and assignment:
                if str(val) == "EXTERNAL":
                    cell_val = f'<span style="color:#9A8F7E;font-style:italic">External</span>'
                else:
                    cell_val = f'<span style="color:#3A7D44;font-weight:500">Internal</span>'
            else:
                cell_val = val if pd.notna(val) else "—"
            cells += f"<td>{cell_val}</td>"
        rows_html += f'<tr class="{row_class}">{cells}</tr>'

    headers = "".join(f"<th>{c}</th>" for c in df.columns)
    return f'<div style="overflow-x:auto"><table class="custom-table"><thead><tr>{headers}</tr></thead><tbody>{rows_html}</tbody></table></div>'


# ─────────────────────────────────────────
# Load results
# ─────────────────────────────────────────
RESULTS_FILE = "saa_results.xlsx"
if not os.path.exists(RESULTS_FILE):
    st.error("⚠️ `saa_results.xlsx` not found.")
    st.info("Run all cells in `professor_assignment_SAA_1.ipynb` — the last cell (Step 8) generates this file.")
    st.stop()

@st.cache_data
def load_results():
    return (
        pd.read_excel(RESULTS_FILE, sheet_name="KPIs"),
        pd.read_excel(RESULTS_FILE, sheet_name="Scenarios"),
        pd.read_excel(RESULTS_FILE, sheet_name="Assignment"),
        pd.read_excel(RESULTS_FILE, sheet_name="ProfStats"),
        pd.read_excel(RESULTS_FILE, sheet_name="StableAssignments"),
    )

kpis_df, scenarios_df, assignment_df, prof_stats_df, stable_df = load_results()

k               = kpis_df.iloc[0]
STATUS          = k["status"]
OBJ             = k["objective"]
AVG_EXT         = k["avg_ext_groups"]
MIN_EXT         = int(k["min_ext_groups"])
MAX_EXT         = int(k["max_ext_groups"])
MOST_PROB_S     = int(k["most_probable_scenario"])
MOST_COMMON_EXT = int(k["most_common_ext"])
S               = int(k["S"])
happiness_list  = scenarios_df["happiness"].tolist()
ext_groups_list = scenarios_df["ext_groups"].tolist()

PLOTLY_LAYOUT = dict(
    plot_bgcolor="#FDFAF4", paper_bgcolor="#F5F0E8",
    font=dict(family="Inter, sans-serif", color="#2C2C2C", size=11),
    margin=dict(t=30, b=30, l=10, r=10),
)

# ─────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────
st.markdown('<div class="main-title">Professor Assignment — SAA Results</div>', unsafe_allow_html=True)
st.markdown(f'<div class="subtitle">Sample Average Approximation &nbsp;·&nbsp; S = {S} scenarios &nbsp;·&nbsp; seed = 42 &nbsp;·&nbsp; CBC Solver (PuLP)</div>', unsafe_allow_html=True)

c1,c2,c3,c4,c5 = st.columns(5)
cards = [
    ("Status",              f'<div class="kpi-value green">{STATUS}</div>'),
    ("Expected Happiness",  f'<div class="kpi-value">{OBJ}</div>'),
    ("Avg External Groups", f'<div class="kpi-value">{AVG_EXT:.1f}</div>'),
    ("Min / Max External",  f'<div class="kpi-value">{MIN_EXT} / {MAX_EXT}</div>'),
    ("Most Probable",       f'<div class="kpi-value">Sc. {MOST_PROB_S} <span style="font-size:1rem;color:#8A8070;font-family:Inter">({MOST_COMMON_EXT} ext)</span></div>'),
]
for col, (label, val) in zip([c1,c2,c3,c4,c5], cards):
    with col:
        st.markdown(f'<div class="kpi-card"><div class="kpi-label">{label}</div>{val}</div>', unsafe_allow_html=True)

st.markdown("<hr>", unsafe_allow_html=True)

# ─────────────────────────────────────────
# TABS
# ─────────────────────────────────────────
tab1, tab2, tab3 = st.tabs([
    "   Group Assignment by Trimester   ",
    "   Teaching Load by Professor   ",
    "   External Professors Required   ",
])

# ══════════════════════════════════════════
# TAB 1
# ══════════════════════════════════════════
with tab1:
    st.markdown(f'<div class="section-header">Group Assignment — Most Probable Scenario (Scenario {MOST_PROB_S} · {MOST_COMMON_EXT} External Professors)</div>', unsafe_allow_html=True)

    _, col_filter = st.columns([3,1])
    with col_filter:
        trim_f = st.multiselect("Trimester", [1,2,3], default=[1,2,3], key="t1")
        type_f = st.multiselect("Type", ["INTERNAL","EXTERNAL"], default=["INTERNAL","EXTERNAL"], key="t1t")

    adf = assignment_df[
        assignment_df["Trimester"].isin(trim_f) &
        assignment_df["Type"].isin(type_f)
    ].copy()
    adf["Pref."] = adf["Preference"].apply(lambda v: str(int(v)) if pd.notna(v) else "—")

    for trim in sorted(adf["Trimester"].unique()):
        st.markdown(f'<div class="trim-header">Trimester {trim}</div>', unsafe_allow_html=True)
        tdf = adf[adf["Trimester"]==trim][["Code","Course","Credits","Group","Professor","Pref.","Type"]].reset_index(drop=True)
        st.markdown(df_to_html(tdf, assignment=True), unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

    st.markdown('<div class="section-header">Internal vs External Groups per Trimester</div>', unsafe_allow_html=True)
    summary = assignment_df.groupby(["Trimester","Type"]).size().reset_index(name="Count")
    fig = px.bar(summary, x="Trimester", y="Count", color="Type", barmode="group",
                 color_discrete_map={"INTERNAL":"#5C4F3A","EXTERNAL":"#C8BFB0"}, text="Count")
    fig.update_traces(textposition="outside", textfont=dict(size=11))
    fig.update_layout(**PLOTLY_LAYOUT, barmode="group", bargap=0.3, bargroupgap=0.1,
                      xaxis=dict(tickmode="array",tickvals=[1,2,3],ticktext=["Trimester 1","Trimester 2","Trimester 3"],showgrid=False,linecolor="#C8BFB0"),
                      yaxis=dict(showgrid=True,gridcolor="#EDE8DF",linecolor="#C8BFB0"),
                      legend=dict(title="",orientation="h",yanchor="bottom",y=1.02,xanchor="right",x=1,font=dict(size=11)))
    st.plotly_chart(fig, use_container_width=True)

# ══════════════════════════════════════════
# TAB 2
# ══════════════════════════════════════════
with tab2:
    st.markdown('<div class="section-header">Teaching Load per Professor — Most Probable Scenario</div>', unsafe_allow_html=True)

    wdf = assignment_df[assignment_df["Type"]=="INTERNAL"].copy()
    _, col_filter2 = st.columns([2,1])
    with col_filter2:
        sel_profs = st.multiselect("Professors", sorted(wdf["Professor"].unique()),
                                   default=sorted(wdf["Professor"].unique()), key="t2p")

    for prof in sel_profs:
        pdf = wdf[wdf["Professor"]==prof]
        total_cred = int(pdf["Credits"].sum())
        ps_row = prof_stats_df[prof_stats_df["Professor"]==prof].iloc[0]
        mn, mx = int(ps_row["Min_Credits"]), int(ps_row["Max_Credits"])
        avg_pref = pdf["Preference"].mean()

        with st.expander(
            f"{prof}  ·  {total_cred} credits  (min {mn} / max {mx})  ·  {len(pdf)} groups  ·  avg preference {avg_pref:.1f}",
            expanded=False
        ):
            disp = pdf[["Trimester","Code","Course","Credits","Group","Preference"]].copy()
            disp["Preference"] = disp["Preference"].apply(lambda v: str(int(v)) if pd.notna(v) else "—")

            # Build custom table with pref coloring
            rows_html = ""
            for _, row in disp.iterrows():
                try: p = int(row["Preference"])
                except: p = -1
                rc = "pref-5" if p==5 else "pref-4" if p==4 else "pref-3" if p==3 else "pref-1" if p<=1 and p>=0 else ""
                cells = "".join(f"<td>{v}</td>" for v in row)
                rows_html += f'<tr class="{rc}">{cells}</tr>'
            headers = "".join(f"<th>{c}</th>" for c in disp.columns)
            st.markdown(f'<table class="custom-table"><thead><tr>{headers}</tr></thead><tbody>{rows_html}</tbody></table>', unsafe_allow_html=True)

            stable_prof = stable_df[stable_df["Professor"]==prof].sort_values("Pct_Scenarios", ascending=False)
            if not stable_prof.empty:
                st.markdown("<br>", unsafe_allow_html=True)
                st.markdown('<div style="font-size:0.7rem;font-weight:600;text-transform:uppercase;letter-spacing:0.8px;color:#8A8070;margin-bottom:6px">Stable assignments (&gt;50% of scenarios)</div>', unsafe_allow_html=True)
                pills = "".join(
                    f'<span class="stable-pill"><code style="font-size:0.73rem;background:none;padding:0">{sr["Code"]}</code> · {sr["Course"]} · <span class="stable-pct">{int(sr["Pct_Scenarios"])}%</span> · pref {int(sr["Preference"])}</span>'
                    for _, sr in stable_prof.iterrows()
                )
                st.markdown(pills, unsafe_allow_html=True)

    st.markdown('<div class="section-header">Expected Credits & Happiness per Professor</div>', unsafe_allow_html=True)
    ps_f = prof_stats_df[prof_stats_df["Professor"].isin(sel_profs)]
    fig2 = go.Figure()
    fig2.add_trace(go.Bar(x=ps_f["Professor"], y=ps_f["Exp_Credits"], name="Exp. Credits",
                          marker_color="#5C4F3A", text=ps_f["Exp_Credits"].round(1), textposition="outside", textfont=dict(size=10)))
    fig2.add_trace(go.Bar(x=ps_f["Professor"], y=ps_f["Exp_Happiness"], name="Exp. Happiness",
                          marker_color="#A8C5B0", text=ps_f["Exp_Happiness"].round(1), textposition="outside", textfont=dict(size=10)))
    for _, row in ps_f.iterrows():
        fig2.add_shape(type="line", x0=row["Professor"], x1=row["Professor"],
                       y0=row["Min_Credits"], y1=row["Max_Credits"],
                       line=dict(color="#C0392B", width=2, dash="solid"))
    fig2.update_layout(**PLOTLY_LAYOUT, barmode="group", bargap=0.3, bargroupgap=0.08,
                       xaxis=dict(showgrid=False, linecolor="#C8BFB0"),
                       yaxis=dict(showgrid=True, gridcolor="#EDE8DF", linecolor="#C8BFB0"),
                       legend=dict(title="", orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1, font=dict(size=11)))
    st.plotly_chart(fig2, use_container_width=True)
    st.markdown('<div class="info-box">Red lines indicate the min–max credit range per professor.</div>', unsafe_allow_html=True)

    st.markdown('<div class="section-header">Summary Table</div>', unsafe_allow_html=True)
    ps_disp = ps_f[["Professor","Exp_Credits","Min_Credits","Max_Credits","Exp_Happiness"]].copy()
    ps_disp.columns = ["Professor","Exp. Credits","Min","Max","Exp. Happiness"]
    rows_html = ""
    for _, row in ps_disp.iterrows():
        cells = "".join(f"<td>{v}</td>" for v in row)
        rows_html += f"<tr>{cells}</tr>"
    headers = "".join(f"<th>{c}</th>" for c in ps_disp.columns)
    st.markdown(f'<table class="custom-table"><thead><tr>{headers}</tr></thead><tbody>{rows_html}</tbody></table>', unsafe_allow_html=True)

# ══════════════════════════════════════════
# TAB 3
# ══════════════════════════════════════════
with tab3:
    st.markdown(f'<div class="section-header">Groups Assigned to External Professors — Most Probable Scenario ({MOST_COMMON_EXT} groups)</div>', unsafe_allow_html=True)

    edf = assignment_df[assignment_df["Type"]=="EXTERNAL"].copy()
    edf["Note"] = "Requires hiring"
    _, col_y = st.columns([3,1])
    with col_y:
        trim_e = st.multiselect("Trimester", [1,2,3], default=[1,2,3], key="t3")

    edf_f = edf[edf["Trimester"].isin(trim_e)]
    for trim in sorted(edf_f["Trimester"].unique()):
        st.markdown(f'<div class="trim-header">Trimester {trim}</div>', unsafe_allow_html=True)
        tdf = edf_f[edf_f["Trimester"]==trim][["Code","Course","Credits","Group","Note"]].reset_index(drop=True)
        rows_html = "".join(f'<tr>{"".join(f"<td>{v}</td>" for v in row)}</tr>' for _, row in tdf.iterrows())
        headers = "".join(f"<th>{c}</th>" for c in tdf.columns)
        st.markdown(f'<table class="custom-table"><thead><tr>{headers}</tr></thead><tbody>{rows_html}</tbody></table>', unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(f'<div class="info-box">Total external groups in most probable scenario: <strong>{len(edf_f)}</strong></div>', unsafe_allow_html=True)

    st.markdown('<div class="section-header">Distribution of External Groups Across All Scenarios</div>', unsafe_allow_html=True)
    dist = Counter(ext_groups_list)
    dist_data = pd.DataFrame([{"External Groups":k,"Scenarios":v,"Probability (%)":round(v/S*100,1)} for k,v in sorted(dist.items())])
    fig3 = px.bar(dist_data, x="External Groups", y="Scenarios", text="Probability (%)",
                  color="Scenarios", color_continuous_scale=["#D9D2C5","#5C4F3A"])
    fig3.update_traces(texttemplate="%{text}%", textposition="outside", textfont=dict(size=11))
    fig3.update_layout(**PLOTLY_LAYOUT, xaxis=dict(dtick=1,showgrid=False,linecolor="#C8BFB0",title="Number of External Groups Needed"),
                       yaxis=dict(showgrid=True,gridcolor="#EDE8DF",linecolor="#C8BFB0",title="Number of Scenarios"), coloraxis_showscale=False)
    st.plotly_chart(fig3, use_container_width=True)

    col_t1, col_t2 = st.columns(2)
    with col_t1:
        rows_html = "".join(f'<tr>{"".join(f"<td>{v}</td>" for v in row)}</tr>' for _, row in dist_data.iterrows())
        headers = "".join(f"<th>{c}</th>" for c in dist_data.columns)
        st.markdown(f'<table class="custom-table"><thead><tr>{headers}</tr></thead><tbody>{rows_html}</tbody></table>', unsafe_allow_html=True)
    with col_t2:
        st.markdown('<div class="section-header">Happiness Distribution</div>', unsafe_allow_html=True)
        avg_h = sum(happiness_list)/len(happiness_list)
        fig4 = px.histogram(x=happiness_list, nbins=10, labels={"x":"Total Happiness","y":"Scenarios"},
                            color_discrete_sequence=["#5C4F3A"])
        fig4.add_vline(x=avg_h, line_dash="dash", line_color="#C0392B", line_width=1.5,
                       annotation_text=f"Avg {avg_h:.1f}", annotation_position="top right",
                       annotation_font=dict(size=11, color="#C0392B"))
        fig4.update_layout(**PLOTLY_LAYOUT,
                           xaxis=dict(showgrid=False, linecolor="#C8BFB0"),
                           yaxis=dict(showgrid=True, gridcolor="#EDE8DF", linecolor="#C8BFB0"))
        st.plotly_chart(fig4, use_container_width=True)