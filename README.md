# Flaky Test Detector & Analytics Dashboard

## 1. Project Overview

The Flaky Test Detector & Analytics Dashboard is a Python-based application designed to identify flaky tests in software testing environments.

A flaky test is a test case that produces inconsistent results, sometimes passing and sometimes failing under similar conditions.

This project analyzes historical test execution data and identifies unstable test cases using Python and data analysis techniques. It provides an interactive dashboard to visualize test stability, execution history and performance.

## 2. Objectives

- Identify flaky and stable test cases.
- Calculate flakiness scores and pass rates.
- Analyze test execution results.
- Monitor module-wise stability and failures.
- Generate smart insights about test reliability.
- Visualize testing metrics through an interactive dashboard.
- Generate downloadable PDF analysis reports.

## 3. Technologies Used

- **Python** – Core programming language.
- **Pandas** – Data processing and analysis.
- **NumPy** – Numerical operations.
- **Streamlit** – Interactive dashboard development.
- **Plotly** – Data visualization.
- **Pytest** – Automated testing.
- **ReportLab** – PDF report generation.
- **Git and GitHub** – Version control and project hosting.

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

- Automatic detection of flaky and stable tests.
- Calculation of pass rates and flakiness scores.
- Identification of top flaky tests.
- Interactive Streamlit analytics dashboard.
- Module-wise stability and failure analysis.
- Smart Insights for identifying important testing patterns.
- Test Reliability Ranking based on execution results.
- Test Execution History with execution analysis.
- Interactive charts and visualizations using Plotly.
- CSV file upload and filtered data export.
- Downloadable PDF analysis reports using ReportLab.
- Sidebar filters for analyzing test results.

## 6. Working Methodology

1. Historical test execution data is collected in CSV format.
2. Pandas loads and processes the dataset.
3. Test results are grouped based on test ID, test name and module.
4. Tests having both Pass and Fail results are identified as flaky.
5. Flakiness scores and pass rates are calculated.
6. Module-wise failure and stability metrics are analyzed.
7. Smart insights and reliability rankings are generated.
8. Test execution history is displayed through interactive visualizations.
9. Analysis results can be downloaded as CSV and PDF reports.

## 7. Installation and Execution

### Step 1: Clone the repository

```bash
git clone https://github.com/vineethavinod4044-commits/flaky-test-detector.git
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

The dashboard will open in your browser.

## 8. Automated Testing

The project uses Pytest to verify the flaky-test detection logic.

Run the following command:

```bash
python -m pytest tests/test_flaky_detector.py -v
```

**Test Results:** 6 test cases passed successfully.

## 9. Expected Outcome

The application provides an interactive view of test execution reliability by identifying flaky tests, calculating stability metrics, analyzing execution history and presenting analytical results through a dashboard.

Users can also generate PDF reports to download and review their test analysis.

## 10. Conclusion

The Flaky Test Detector & Analytics Dashboard demonstrates how Python-based data analysis can be applied to software testing.

It helps identify inconsistent test behaviour, analyze execution history, understand module-wise stability and generate reports through an interactive dashboard.

## 11. Future Enhancements

- Integration with real-time testing frameworks.
- Support for larger historical datasets.
- Advanced machine learning-based flaky-test prediction.
- Integration with CI/CD pipelines.
- Automated test result monitoring.
- Additional dashboard visualizations.

---

**Developed using Python, Streamlit, Pandas, Plotly and ReportLab.**
