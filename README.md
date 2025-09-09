# Instagram Test Framework

A test framework for Instagram web pages


## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd TestInstagram
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Install Playwright browsers:
```bash
playwright install
```

## Running Tests

### Run all tests:
```bash
pytest
```

### Run specific test categories:
```bash
# Run smoke tests only
pytest -m smoke

# Run signup page tests
pytest -m signup

# Run login page tests
pytest -m login

# Run home page tests
pytest -m home

```

### Run with specific options:
```bash
# Run with verbose output
pytest -v

# Run in headless mode
pytest --headless

# Run with parallel execution
pytest -n 4

# Generate HTML report
pytest --html=reports/report.html --self-contained-html
```