# SauceDemo UI Automation — Python Selenium + Pytest

Automates 10 scenarios on https://www.saucedemo.com/.

## Requirements
- Python 3.10+
- Google Chrome
- Internet access on first run if Selenium Manager needs to obtain ChromeDriver

## One-time setup (PowerShell)
Run these commands from this project folder:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

## Run all tests
With the virtual environment activated:
```powershell
python -m pytest
```

Pytest launches Chrome, runs the tests, and closes the browser after each test.

## Automated test coverage
1. Valid login with standard_user.
2. Invalid username.
3. Locked-out user.
4. Product inventory count.
5. Sort products by name A to Z.
6. Sort products by price low to high.
7. Add product to cart.
8. Remove product from cart.
9. Checkout validation for missing first name.
10. Successful checkout.

All seeded SauceDemo accounts use password `secret_sauce`.

## Driver handling
Selenium 4 includes Selenium Manager, which normally resolves a compatible ChromeDriver automatically. If your network blocks driver downloads, configure ChromeDriver separately and add it to PATH.

## Optional HTML report
Create a reports folder, then run:
```powershell
mkdir reports
python -m pytest --html=reports/report.html --self-contained-html
```

The manual test plan and API tests are separate assignment deliverables. Investigate and reproduce failures before reporting them as defects.
