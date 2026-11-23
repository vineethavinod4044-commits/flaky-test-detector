
import pandas as pd
import pytest

from src.flaky_detector import detect_flaky_tests


def test_flaky_test_detection():
    data = pd.DataFrame({
        'test_id': ['TC001', 'TC001', 'TC001'],
        'test_name': ['Login Test'] * 3,
        'module': ['Authentication'] * 3,
        'status': ['Pass', 'Fail', 'Pass']
    })

    result = detect_flaky_tests(data)

    assert result.iloc[0]['is_flaky'] == True


def test_stable_test_detection():
    data = pd.DataFrame({
        'test_id': ['TC002', 'TC002'],
        'test_name': ['Search Test'] * 2,
        'module': ['Search'] * 2,
        'status': ['Pass', 'Pass']
    })

    result = detect_flaky_tests(data)

    assert result.iloc[0]['is_flaky'] == False


def test_all_failed_test():
    data = pd.DataFrame({
        'test_id': ['TC003', 'TC003'],
        'test_name': ['Payment Test'] * 2,
        'module': ['Payment'] * 2,
        'status': ['Fail', 'Fail']
    })

    result = detect_flaky_tests(data)

    assert result.iloc[0]['is_flaky'] == False


def test_flakiness_score():
    data = pd.DataFrame({
        'test_id': ['TC004'] * 5,
        'test_name': ['Checkout Test'] * 5,
        'module': ['Checkout'] * 5,
        'status': ['Pass', 'Pass', 'Pass', 'Fail', 'Fail']
    })

    result = detect_flaky_tests(data)

    assert result.iloc[0]['flakiness_score'] == 0.4
    assert result.iloc[0]['pass_rate'] == 60.0


def test_multiple_tests():
    data = pd.DataFrame({
        'test_id': ['TC001', 'TC001', 'TC002', 'TC002'],
        'test_name': ['Login', 'Login', 'Search', 'Search'],
        'module': ['Auth', 'Auth', 'Search', 'Search'],
        'status': ['Pass', 'Fail', 'Pass', 'Pass']
    })

    result = detect_flaky_tests(data)

    assert len(result) == 2
    assert result.iloc[0]['is_flaky'] == True
    assert result.iloc[1]['is_flaky'] == False


def test_empty_dataset():
    data = pd.DataFrame(columns=[
        'test_id', 'test_name', 'module', 'status'
    ])

    result = detect_flaky_tests(data)

    assert result.empty
