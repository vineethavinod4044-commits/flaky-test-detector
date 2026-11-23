import streamlit as st
from src.data_loader import load_test_data
from src.flaky_detector import detect_flaky_tests
from src.metrics import get_summary, get_top_flaky_tests, get_module_stability

st.set_page_config(page_title="Flaky Test Detector", layout="wide")

st.title("Flaky Test Detector & Analytics Dashboard")
st.write("Analyze test execution results to identify unstable (flaky) tests.")

df = load_test_data()

if df is not None:
    flaky_df = detect_flaky_tests(df)
    summary = get_summary(flaky_df)
    top_flaky = get_top_flaky_tests(flaky_df)
    module_stats = get_module_stability(flaky_df)

    # Summary metrics
    st.subheader("Summary")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Tests", summary['total_tests'])
    col2.metric("Flaky Tests", summary['flaky_tests'])
    col3.metric("Stable Tests", summary['stable_tests'])
    col4.metric("Flaky %", f"{summary['flaky_percentage']}%")

    st.markdown("---")

    # Top Flaky Tests
    st.subheader("Top Flaky Tests")
    st.text(top_flaky[['test_id', 'test_name', 'module', 'flakiness_score', 'pass_rate', 'fail_count']].to_string(index=False))

    st.markdown("---")

    # Module Stability
    st.subheader("Module-wise Stability")
    st.text(module_stats.to_string(index=False))

    st.markdown("---")

    # All Tests
    st.subheader("All Tests Analysis")
    st.text(flaky_df.to_string(index=False))

else:
    st.error("Failed to load data.")