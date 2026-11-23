from src.data_loader import load_test_data
from src.flaky_detector import detect_flaky_tests
from src.metrics import get_summary, get_top_flaky_tests, get_module_stability

# Load data
df = load_test_data()

if df is not None:
    print("\n----- First 5 rows of data -----")
    print(df.head())

    # Detect flaky tests
    flaky_df = detect_flaky_tests(df)

    print("\n----- Flaky Test Detection Results -----")
    print(flaky_df)

    # Summary
    summary = get_summary(flaky_df)
    print("\n----- Summary -----")
    print(f"Total Tests       : {summary['total_tests']}")
    print(f"Flaky Tests       : {summary['flaky_tests']}")
    print(f"Stable Tests      : {summary['stable_tests']}")
    print(f"Flaky Percentage  : {summary['flaky_percentage']}%")

    # Top flaky tests
    print("\n----- Top Flaky Tests -----")
    top_flaky = get_top_flaky_tests(flaky_df)
    print(top_flaky[['test_id', 'test_name', 'module', 'flakiness_score', 'pass_rate']])

    # Module stability
    print("\n----- Module Stability -----")
    module_stats = get_module_stability(flaky_df)
    print(module_stats)