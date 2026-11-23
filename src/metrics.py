def get_summary(flaky_df):
    """
    Generate overall summary metrics
    """
    total_tests = len(flaky_df)
    flaky_tests = len(flaky_df[flaky_df['is_flaky'] == True])
    stable_tests = total_tests - flaky_tests

    summary = {
        'total_tests': total_tests,
        'flaky_tests': flaky_tests,
        'stable_tests': stable_tests,
        'flaky_percentage': round((flaky_tests / total_tests) * 100, 2) if total_tests > 0 else 0
    }
    return summary


def get_top_flaky_tests(flaky_df, top_n=5):
    """
    Return top N most flaky tests
    """
    flaky_only = flaky_df[flaky_df['is_flaky'] == True]
    top_flaky = flaky_only.sort_values(by='flakiness_score', ascending=False).head(top_n)
    return top_flaky


def get_module_stability(flaky_df):
    """
    Calculate stability by module
    """
    module_stats = flaky_df.groupby('module').agg({
        'is_flaky': 'sum',
        'test_id': 'count'
    }).reset_index()

    module_stats.columns = ['module', 'flaky_count', 'total_tests']
    module_stats['stable_count'] = module_stats['total_tests'] - module_stats['flaky_count']
    module_stats['stability_percentage'] = round(
        (module_stats['stable_count'] / module_stats['total_tests']) * 100, 2
    )

    return module_stats