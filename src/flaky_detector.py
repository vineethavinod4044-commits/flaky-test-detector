import pandas as pd

def detect_flaky_tests(df):
    """
    Detect flaky tests from the test results data.
    A test is considered flaky if it has both Pass and Fail results.
    """
    grouped = df.groupby(['test_id', 'test_name', 'module'])

    results = []

    for (test_id, test_name, module), group in grouped:
        total_runs = len(group)
        pass_count = len(group[group['status'] == 'Pass'])
        fail_count = len(group[group['status'] == 'Fail'])

        is_flaky = pass_count > 0 and fail_count > 0

        if total_runs > 0:
            flakiness_score = min(pass_count, fail_count) / total_runs
        else:
            flakiness_score = 0

        pass_rate = (pass_count / total_runs) * 100 if total_runs > 0 else 0

        results.append({
            'test_id': test_id,
            'test_name': test_name,
            'module': module,
            'total_runs': total_runs,
            'pass_count': pass_count,
            'fail_count': fail_count,
            'pass_rate': round(pass_rate, 2),
            'is_flaky': is_flaky,
            'flakiness_score': round(flakiness_score, 3)
        })

    result_df = pd.DataFrame(results)
    return result_df