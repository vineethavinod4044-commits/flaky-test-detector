# Flaky Test Detector & Analytics Dashboard

## 1. Project Overview

The Flaky Test Detector & Analytics Dashboard is a Python-based application designed to identify flaky tests in software testing environments.

A flaky test is a test case that produces inconsistent results, sometimes passing and sometimes failing under similar conditions.

This project analyzes historical test execution data and identifies unstable test cases using Python and data analysis techniques. It provides an interactive dashboard to visualize test stability and performance.

## 2. Objectives

- Identify flaky and stable test cases.
- Calculate flakiness scores.
- Analyze test execution results.
- Monitor module-wise stability.
- Visualize testing metrics through an interactive dashboard.
- Improve understanding of software testing reliability.

## 3. Technologies Used

- Python – Core programming language.
- Pandas – Data processing and analysis.
- NumPy – Numerical operations.
- Streamlit – Interactive dashboard development.
- Plotly – Data visualization.
- Pytest – Automated testing.
- Git and GitHub – Version control and project hosting.

## 4. Project Structure

```text
flaky-test-detector/
│
├── data/
│   └── test_results.csv
│
├── src/
│   ├── data_loader.py
│   ├── flaky_detector.py
│   └── metrics.py
│
├── tests/
│   └── test_flaky_detector.py
│
├── app.py
├── requirements.txt
└── README.md
```

## 5. Key Features

- Automatic detection of flaky tests.
- Calculation of pass rate and flakiness score.
- Identification of top flaky tests.
- Module-wise stability analysis.
- Interactive Streamlit dashboard.
- Automated testing using Pytest.

## 6. Working Methodology

1. Historical test execution data is collected in CSV format.
2. Pandas loads and processes the dataset.
3. Test results are grouped based on test ID, test name and module.
4. Tests having both Pass and Fail results are identified as flaky.
5. Flakiness scores and pass rates are calculated.
6. Summary metrics are displayed through the Streamlit dashboard.

## 7. Installation and Execution

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the project

```bash
cd flaky-test-detector
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the dashboard

```bash
python -m streamlit run app.py
```

## 8. Automated Testing

The project uses Pytest to verify the flaky-test detection logic.

Run the following command:

```bash
python -m pytest tests/test_flaky_detector.py -v
```

Current test results: 6 test cases passed successfully.

## 9. Expected Outcome

The application provides an interactive view of test execution reliability by identifying flaky tests, calculating stability metrics and presenting analytical results through a dashboard.

## 10. Conclusion

The Flaky Test Detector & Analytics Dashboard demonstrates how Python-based data analysis can be applied to software testing. It helps identify inconsistent test behaviour, analyze execution history and understand module-wise stability through visual representations.

## 11. Future Enhancements

- Integration with real-time testing frameworks.
- Support for larger historical datasets.
- Advanced flaky-test prediction techniques.
- Automated test reports.
- Additional dashboard visualizations.
