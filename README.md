# Swag Labs Automation Framework

End-to-end UI automation framework validating Login and Add to Cart functionality of the Swag Labs demo application (https://www.saucedemo.com/)

Built with Python, Playwright, and Pytest, following modern automation and packaging best practices.

## Tech Stack

- Python 3.13+
- Playwright
- Pytest
- pytest-playwright
- pytest-html
- pyproject.toml (modern dependency management)
- src/ project layout

## Test Coverage

- Successful login validation
- Add product to cart
- Cart item verification

## Framework Design

- Page Object Model (POM)
- Pytest fixtures for setup/teardown
- Config-driven credentials
- Centralized logging utility
- Automatic screenshot capture on failure
- HTML test reporting
- Modular src/ layout for scalability

## Setup

1. Create virtual environment
```bash
python -m venv venv
```
2. Activate (Windows)
```bash
venv\Scripts\activate
```
3. Install dependencies
```bash
pip install -e .
```
4. Install Playwright browsers
```bash
playwright install
```
## Run Tests
```bash
pytest
```
Run with specific browser:
```bash
pytest --browser chromium
```

## Test Artifacts

On test failure:
- Screenshots saved in reports/screenshots/
- Logs saved in reports/logs/
- HTML report generated for analysis