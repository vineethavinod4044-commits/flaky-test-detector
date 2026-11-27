
import streamlit as st
import pandas as pd
import plotly.express as px
from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Flaky Test Detector",
    page_icon="🧪",
    layout="wide"
)

# ==========================================
# 2. CUSTOM DESIGN
# ==========================================

st.markdown("""
<style>
    .main {
        background-color: #111318;
    }

    div[data-testid="stMetric"] {
        background-color: #20242e;
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #343a46;
    }

    div[data-testid="stMetricLabel"] {
        color: #b8c3d6;
    }

    div[data-testid="stMetricValue"] {
        color: #ffffff;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. DASHBOARD TITLE
# ==========================================

st.title("🧪 Flaky Test Detector")
st.markdown("### Test Reliability & Analytics Dashboard")

st.caption(
    "Identify unstable tests, monitor failures "
    "and analyze test reliability."
)

# ==========================================
# 4. LOAD SAMPLE DATA
# ==========================================

@st.cache_data
def load_data():
    return pd.read_csv("data/test_results.csv")


# ==========================================
# 5. CSV UPLOAD
# ==========================================

st.sidebar.title("🔍 Dashboard Filters")

st.sidebar.subheader("📂 Upload Test Data")

uploaded_file = st.sidebar.file_uploader(
    "Upload your test results CSV",
    type=["csv"]
)

if uploaded_file is not None:

    try:
        df = pd.read_csv(uploaded_file)
        data_source = "Uploaded CSV"

        st.sidebar.success("CSV uploaded successfully!")

    except Exception as e:

        st.error(f"Unable to read CSV: {e}")
        st.stop()

else:

    df = load_data()
    data_source = "Sample Dataset"

# ==========================================
# 6. DATA VALIDATION
# ==========================================

required_columns = [
    "test_id",
    "test_name",
    "module",
    "status"
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:

    st.error(
        "Missing required columns: "
        + ", ".join(missing_columns)
    )

    st.info(
        "Required columns: test_id, test_name, module, status"
    )

    st.stop()

if df.empty:

    st.error("The CSV file contains no records.")
    st.stop()

# Remove rows with missing required values

original_count = len(df)

df = df.dropna(
    subset=required_columns
).copy()

removed_count = original_count - len(df)

if removed_count > 0:

    st.warning(
        f"{removed_count} rows with missing values were removed."
    )

if df.empty:

    st.error("No valid records found.")
    st.stop()

# Convert columns to text

for col in ["test_id", "test_name", "module"]:

    df[col] = df[col].astype(str).str.strip()

# Normalize test status

df["status"] = (
    df["status"]
    .astype(str)
    .str.strip()
    .str.lower()
    .map({
        "pass": "Pass",
        "passed": "Pass",
        "fail": "Fail",
        "failed": "Fail"
    })
)

invalid_count = df["status"].isna().sum()

if invalid_count > 0:

    st.warning(
        f"{invalid_count} rows with unsupported status "
        "were removed. Use Pass or Fail."
    )

df = df.dropna(subset=["status"]).copy()

if df.empty:

    st.error("No valid Pass/Fail test results found.")
    st.stop()

st.sidebar.caption(f"Data source: {data_source}")
st.sidebar.caption(f"Valid records: {len(df)}")

# ==========================================
# 7. DATA PROCESSING
# ==========================================

summary = df.groupby(
    ["test_id", "test_name", "module"]
).agg(
    total_runs=("status", "count"),
    pass_count=("status", lambda x: (x == "Pass").sum()),
    fail_count=("status", lambda x: (x == "Fail").sum())
).reset_index()

# Pass rate

summary["pass_rate"] = (
    summary["pass_count"] /
    summary["total_runs"] * 100
).round(2)

# Flaky test detection
# A test is flaky if it has both Pass and Fail results

summary["is_flaky"] = (
    (summary["pass_count"] > 0) &
    (summary["fail_count"] > 0)
)

# Flakiness score

summary["flakiness_score"] = (
    summary[["pass_count", "fail_count"]].min(axis=1)
    / summary["total_runs"] * 100
).round(2)

summary["test_status"] = summary["is_flaky"].map({
    True: "Flaky",
    False: "Stable"
})

# ==========================================
# 8. SIDEBAR FILTERS
# ==========================================

st.sidebar.divider()

modules = ["All"] + sorted(
    summary["module"].unique().tolist()
)

selected_module = st.sidebar.selectbox(
    "Select Module",
    modules,
    key="module_filter"
)

search = st.sidebar.text_input(
    "🔎 Search Test",
    placeholder="Enter test name or ID...",
    key="test_search"
)

min_flakiness = st.sidebar.slider(
    "Minimum Flakiness Score (%)",
    0,
    50,
    0,
    key="flakiness_filter"
)

selected_status = st.sidebar.selectbox(
    "Test Status",
    ["All", "Flaky", "Stable"],
    key="status_filter"
)


# Reset filter function

def reset_filters():

    st.session_state["module_filter"] = "All"
    st.session_state["test_search"] = ""
    st.session_state["flakiness_filter"] = 0
    st.session_state["status_filter"] = "All"


st.sidebar.button(
    "🔄 Reset Filters",
    on_click=reset_filters
)

# ==========================================
# 9. APPLY FILTERS
# ==========================================

filtered = summary.copy()

if selected_module != "All":

    filtered = filtered[
        filtered["module"] == selected_module
    ]

if search:

    filtered = filtered[
        filtered["test_name"].str.contains(
            search,
            case=False,
            na=False
        )
        |
        filtered["test_id"].str.contains(
            search,
            case=False,
            na=False
        )
    ]

filtered = filtered[
    filtered["flakiness_score"] >= min_flakiness
]

if selected_status != "All":

    filtered = filtered[
        filtered["test_status"] == selected_status
    ]

# ==========================================
# 10. PERFORMANCE OVERVIEW
# ==========================================

st.divider()

st.header("📊 Performance Overview")

total_tests = len(filtered)

flaky_tests = int(
    filtered["is_flaky"].sum()
)

avg_flakiness = (
    filtered["flakiness_score"].mean()
    if total_tests > 0 else 0
)

total_runs = filtered["total_runs"].sum()

overall_pass_rate = (
    filtered["pass_count"].sum() / total_runs * 100
    if total_runs > 0 else 0
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Tests",
    total_tests
)

col2.metric(
    "Flaky Tests",
    flaky_tests
)

col3.metric(
    "Avg Flakiness",
    f"{avg_flakiness:.1f}%"
)

col4.metric(
    "Overall Pass Rate",
    f"{overall_pass_rate:.1f}%"
)

# ==========================================
# 11. INTERACTIVE CHARTS
# ==========================================

st.divider()

st.header("📈 Test Analytics")

if not filtered.empty:

    col1, col2 = st.columns(2)

    # PIE CHART

    with col1:

        st.subheader("Flaky vs Stable Tests")

        status_counts = (
            filtered["test_status"]
            .value_counts()
            .reindex(
                ["Flaky", "Stable"],
                fill_value=0
            )
            .rename_axis("Status")
            .reset_index(name="Count")
        )

        fig1 = px.pie(
            status_counts,
            names="Status",
            values="Count",
            hole=0.55,
            color="Status",
            color_discrete_map={
                "Flaky": "#ff4b4b",
                "Stable": "#21c55d"
            }
        )

        fig1.update_layout(
            template="plotly_dark",
            margin=dict(t=20, b=20)
        )

        st.plotly_chart(
            fig1,
            use_container_width=True
        )

    # MODULE-WISE BAR CHART

    with col2:

        st.subheader("Module-wise Flaky Tests")

        module_data = (
            filtered[filtered["is_flaky"]]
            .groupby("module")
            .size()
            .reset_index(name="Flaky Tests")
        )

        if not module_data.empty:

            fig2 = px.bar(
                module_data,
                x="module",
                y="Flaky Tests",
                color="Flaky Tests",
                color_continuous_scale="Reds",
                text_auto=True
            )

            fig2.update_layout(
                template="plotly_dark",
                xaxis_title="Module",
                yaxis_title="Flaky Tests"
            )

            st.plotly_chart(
                fig2,
                use_container_width=True
            )

        else:

            st.info("No flaky tests found.")

    # TEST-WISE FLAKINESS CHART

    st.subheader("Test-wise Flakiness Score")

    chart_data = filtered.sort_values(
        "flakiness_score",
        ascending=False
    ).head(10)

    fig3 = px.bar(
        chart_data,
        x="test_name",
        y="flakiness_score",
        color="test_status",
        color_discrete_map={
            "Flaky": "#ff4b4b",
            "Stable": "#21c55d"
        },
        text_auto=".1f"
    )

    fig3.update_layout(
        template="plotly_dark",
        xaxis_title="Test Name",
        yaxis_title="Flakiness Score (%)",
        yaxis_range=[0, 100]
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

else:

    st.warning("No tests match your selected filters.")

# ==========================================
# 12. DETAILED TEST RESULTS
# ==========================================

st.divider()

st.header("📋 Detailed Test Results")

if not filtered.empty:

    display_data = filtered.sort_values(
        "flakiness_score",
        ascending=False
    ).copy()

    display_data = display_data[
        [
            "test_id",
            "test_name",
            "module",
            "total_runs",
            "pass_count",
            "fail_count",
            "pass_rate",
            "flakiness_score",
            "test_status"
        ]
    ]

    st.dataframe(
        display_data,
        use_container_width=True,
        hide_index=True
    )

    # ======================================
    # 13. DOWNLOAD CSV REPORT
    # ======================================

    csv = display_data.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="⬇️ Download Filtered Results (CSV)",
        data=csv,
        file_name="flaky_test_report.csv",
        mime="text/csv"
    )

else:

    st.info("No results available to download.")

# ==========================================
# TEST RELIABILITY RANKING
# ==========================================

st.divider()
st.header("🏆 Test Reliability Ranking")

if not summary.empty:

    ranking = summary.copy()

    ranking["Pass Rate (%)"] = (
        ranking["pass_count"] / ranking["total_runs"] * 100
    ).round(2)

    ranking["Failure Rate (%)"] = (
        ranking["fail_count"] / ranking["total_runs"] * 100
    ).round(2)

    ranking["Reliability Status"] = ranking.apply(
        lambda row:
            "Flaky" if row["is_flaky"]
            else "Stable - Passed" if row["pass_count"] > 0
            else "Stable - Failed",
        axis=1
    )

    ranking = ranking.sort_values(
        "Pass Rate (%)", ascending=False
    )

    st.dataframe(
        ranking[
            [
                "test_name",
                "Pass Rate (%)",
                "Failure Rate (%)",
                "Reliability Status"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

else:
    st.info("No test data available for ranking.")

# ==========================================
# FAILURE SUMMARY BY MODULE
# ==========================================

st.divider()
st.header("⚠️ Module-wise Failure Summary")

if not summary.empty:

    failure_summary = (
        summary.groupby("module")
        .agg(
            Total_Tests=("test_id", "count"),
            Failed_Executions=("fail_count", "sum"),
            Flaky_Tests=("is_flaky", "sum")
        )
        .reset_index()
        .sort_values("Failed_Executions", ascending=False)
    )

    st.dataframe(
        failure_summary,
        use_container_width=True,
        hide_index=True
    )

else:
    st.info("No test data available.")

# ==========================================
# SMART INSIGHTS
# ==========================================

st.divider()
st.header("🧠 Smart Insights")

if not summary.empty:

    most_flaky = summary.sort_values(
        "flakiness_score", ascending=False
    ).iloc[0]

    st.subheader("🔍 Dashboard Findings")

    col1, col2 = st.columns(2)

    with col1:
        st.info(
            f"Most Flaky Test: {most_flaky['test_name']}"
        )

    with col2:
        st.warning(
            f"Flakiness Score: {most_flaky['flakiness_score']:.2f}%"
        )

    flaky_count = len(
        summary[summary["is_flaky"] == True]
    )

    stable_count = len(
        summary[summary["is_flaky"] == False]
    )

    st.write(f"✅ Stable Tests: {stable_count}")
    st.write(f"⚠️ Flaky Tests: {flaky_count}")

    if flaky_count == 0:
        st.success("All tests are stable!")
    else:
        st.warning(
            "Some tests show inconsistent results. "
            "Review the flaky tests."
        )

else:
    st.info("No test data available for insights.")

# ==========================================
# 14. TEST EXECUTION HISTORY
# ==========================================

st.divider()

st.header("🕒 Test Execution History")

st.write(
    "Explore individual test executions and "
    "track Pass and Fail results."
)

if not filtered.empty:

    # Get tests available after applying filters

    available_tests = filtered[
        ["test_id", "test_name"]
    ].drop_duplicates()

    test_ids = available_tests["test_id"].tolist()

    test_names = dict(
        zip(
            available_tests["test_id"],
            available_tests["test_name"]
        )
    )

    selected_test = st.selectbox(
        "Select a Test to View History",
        test_ids,
        format_func=lambda x: f"{x} - {test_names[x]}"
    )

    # Get individual execution records

    history = df[
        df["test_id"] == selected_test
    ].copy()

    # Preserve the original CSV row order

    history["Run Number"] = range(
        1, len(history) + 1
    )

    history["Result"] = history["status"]

    # Calculate test statistics

    total_runs = len(history)

    passed = (history["status"] == "Pass").sum()

    failed = (history["status"] == "Fail").sum()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Runs", total_runs)

    col2.metric("Passed Runs", int(passed))

    col3.metric("Failed Runs", int(failed))

    # Execution history chart

    st.subheader("📈 Execution Results")

    history["Result Number"] = (
        history["status"].map({
            "Pass": 1,
            "Fail": 0
        })
    )

    fig_history = px.line(
        history,
        x="Run Number",
        y="Result Number",
        markers=True,
        title="Test Execution Trend",
        hover_data=["Result"],
        labels={
            "Run Number": "Execution Number",
            "Result Number": "Result (1 = Pass, 0 = Fail)"
        }
    )

    fig_history.update_layout(
        template="plotly_dark",
        yaxis=dict(
            tickmode="array",
            tickvals=[0, 1],
            ticktext=["Fail", "Pass"]
        )
    )

    st.plotly_chart(
        fig_history,
        use_container_width=True
    )

    # Individual execution records

    st.subheader("📋 Individual Execution Records")

    st.dataframe(
        history[
            [
                "Run Number",
                "test_id",
                "test_name",
                "module",
                "Result"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

    # Failure analysis

    st.subheader("⚠️ Failure Analysis")

    if failed > 0:

        st.error(
            f"This test has failed {failed} "
            f"times out of {total_runs} executions."
        )

    else:

        st.success(
            "No failed executions found for this test!"
        )

    # Download individual history

    history_csv = history.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        "⬇️ Download Test History",
        data=history_csv,
        file_name=f"{selected_test}_history.csv",
        mime="text/csv"
    )

else:

    st.info(
        "No test execution history available "
        "for the selected filters."
    )


# ==========================================
# PDF REPORT GENERATION
# ==========================================

def generate_pdf_report(report_data):
    """Create a PDF report from the currently filtered test summary."""
    buffer = BytesIO()
    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=35,
        leftMargin=35,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()
    elements = []

    elements.append(
        Paragraph("Flaky Test Detector - Analysis Report", styles["Title"])
    )
    elements.append(Spacer(1, 12))
    elements.append(
        Paragraph(
            "Report generated from the currently selected dashboard data.",
            styles["Normal"]
        )
    )
    elements.append(Spacer(1, 16))

    total_tests_report = len(report_data)
    flaky_tests_report = int(report_data["is_flaky"].sum())
    stable_tests_report = total_tests_report - flaky_tests_report
    total_executions_report = int(report_data["total_runs"].sum())
    total_failures_report = int(report_data["fail_count"].sum())
    total_passes_report = int(report_data["pass_count"].sum())

    summary_rows = [
        ["Metric", "Value"],
        ["Total tests", str(total_tests_report)],
        ["Flaky tests", str(flaky_tests_report)],
        ["Stable tests", str(stable_tests_report)],
        ["Total executions", str(total_executions_report)],
        ["Passed executions", str(total_passes_report)],
        ["Failed executions", str(total_failures_report)]
    ]

    summary_table = Table(summary_rows, colWidths=[230, 230], repeatRows=1)
    summary_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#243B64")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 7),
        ("ALIGN", (1, 1), (1, -1), "CENTER")
    ]))
    elements.append(summary_table)
    elements.append(Spacer(1, 18))
    elements.append(Paragraph("Test-wise Results", styles["Heading2"]))
    elements.append(Spacer(1, 8))

    table_rows = [[
        "Test Name", "Module", "Runs", "Pass", "Fail", "Flaky"
    ]]

    for _, row in report_data.iterrows():
        table_rows.append([
            str(row["test_name"])[:32],
            str(row["module"])[:22],
            str(int(row["total_runs"])),
            str(int(row["pass_count"])),
            str(int(row["fail_count"])),
            "Yes" if bool(row["is_flaky"]) else "No"
        ])

    results_table = Table(
        table_rows,
        colWidths=[135, 100, 45, 45, 45, 45],
        repeatRows=1
    )
    results_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#243B64")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 5),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
    ]))
    elements.append(results_table)

    document.build(elements)
    buffer.seek(0)
    return buffer.getvalue()


st.divider()
st.header("📄 Download PDF Report")

if not filtered.empty:
    pdf_data = generate_pdf_report(filtered)

    st.download_button(
        label="📥 Download Test Analysis PDF",
        data=pdf_data,
        file_name="Flaky_Test_Analysis_Report.pdf",
        mime="application/pdf"
    )
else:
    st.info("No filtered test data available for the PDF report.")


# ==========================================
# FOOTER
# ==========================================

st.divider()
st.caption(
    "🧪 Flaky Test Detector & Analytics Dashboard "
    "| Built using Python, Streamlit, Pandas, Plotly and ReportLab"
)
