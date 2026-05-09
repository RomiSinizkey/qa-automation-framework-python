# Python Automation Testing Framework

Portfolio project for QA Automation and QA Infrastructure interviews. The framework demonstrates API testing with `requests`, UI automation with Playwright, test execution with `pytest`, and HTML reporting with `pytest-html`.

## Technologies Used

- Python 3.10+
- pytest
- Playwright
- requests
- pytest-html
- GitHub Actions

## Project Structure

```text
.
|-- .github/workflows/       # CI pipeline for GitHub Actions
|-- pages/                   # Page Object Model classes for UI tests
|-- reports/                 # Generated pytest-html reports
|-- tests/
|   |-- api/                 # API test cases
|   `-- ui/                  # UI test cases
|-- utils/                   # Shared config and API client helpers
|-- conftest.py              # pytest fixtures used by the test suite
|-- pytest.ini               # pytest settings and default report command
|-- requirements.txt         # Python dependencies
`-- README.md
```

## Demo Systems Under Test

- API tests use ReqRes: https://reqres.in
- UI tests use SauceDemo: https://www.saucedemo.com

## How to Install

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
playwright install chromium
```

## How to Run Tests

Run all tests:

```bash
pytest
```

Run only API tests:

```bash
pytest -m api
```

Run only UI tests:

```bash
pytest -m ui
```

## How to Generate HTML Report

Run tests and generate a self-contained HTML report:

```bash
pytest --html=reports/report.html --self-contained-html
```

The report will be saved in the `reports/` folder. Open `report.html` in your browser to view results, including screenshots for failed UI tests.

## Main Features

- API and UI test automation in Python
- Page Object Model for UI tests
- Screenshots on UI test failure (saved in `screenshots/`)
- HTML reporting with pytest-html
- Explicit waits (no sleeps) for UI stability
- Clean, beginner-friendly code and comments
- Easy configuration for local and CI runs

## Page Object Model (POM) Explained

The Page Object Model is a design pattern that helps keep UI tests clean and maintainable. Each web page is represented by a class (in `pages/`), which contains methods for interacting with that page. This hides selectors and UI logic from the test code, making tests easier to read and update.

Example:

```python
class LoginPage(BasePage):
	def login(self, username, password):
		self.page.fill("#user-name", username)
		self.page.fill("#password", password)
		self.page.click("#login-button")
```

Test code can then call `login_page.login(...)` without worrying about selectors.
```

Run tests with browser visible:

```bash
HEADLESS=false pytest -m ui
```

On Windows PowerShell:

```powershell
$env:HEADLESS="false"; pytest -m ui
```

**Note:** The UI login test file is now named `test_login_ui.py` to avoid import conflicts with API tests.

The HTML report is generated at:

```text
reports/report.html
```

## Configuration

Default values are defined in `utils/config.py`. They can be overridden with environment variables:

```text
REQRES_BASE_URL
REQRES_API_KEY
SAUCEDEMO_BASE_URL
SAUCEDEMO_USERNAME
SAUCEDEMO_PASSWORD
HEADLESS
```

ReqRes currently expects an API key header. This project uses `reqres-free-v1` by default for portfolio/demo usage, and CI can override it with a GitHub secret named `REQRES_API_KEY`.

## How CI Works

The GitHub Actions workflow in `.github/workflows/python-tests.yml` runs on pushes, pull requests, and manual execution.

The pipeline:

1. Checks out the repository.
2. Sets up Python 3.10.
3. Installs Python dependencies.
4. Installs the Playwright Chromium browser.
5. Runs the full pytest suite.
6. Uploads the generated HTML report as a workflow artifact.

## Why This Project Is Relevant for QA Automation

This project shows practical skills expected in QA Automation and Infrastructure interviews:

- Clean pytest test organization.
- API testing with reusable client code.
- UI automation using Playwright.
- Page Object Model for maintainable UI tests.
- Shared fixtures for browser and API setup.
- HTML reporting for test results.
- CI execution through GitHub Actions.
- Environment-based configuration for local and CI runs.

## Example Tests Included

- API: GET users from ReqRes.
- API: POST login to ReqRes.
- UI: valid login to SauceDemo.
- UI: invalid login to SauceDemo.
- UI: add item to cart in SauceDemo.

## Interview Talking Points

When presenting this project, explain that it is small on purpose but built like a real framework:

- `tests/` contains readable test scenarios.
- `pages/` hides UI selectors behind Page Object Model classes.
- `utils/api_client.py` centralizes API calls and headers.
- `conftest.py` provides shared pytest fixtures.
- `pytest.ini` defines default test behavior and report generation.
- GitHub Actions proves the suite can run automatically in CI.

You can also mention possible next improvements: screenshots on UI failures, test data factories, schema validation, retry logic for unstable external demo sites, and Allure reporting.
