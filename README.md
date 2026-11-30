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


## API tests (Reqres)

The file `tests/test_api.py` contains four automated API checks against `https://reqres.in`:

1. GET `/api/users?page=2` — asserts HTTP 200 and user-list response structure.
2. POST `/api/users` — asserts HTTP 201 and the returned `name`, `job`, `id`, and `createdAt` fields.
3. POST `/api/login` with a missing password — asserts HTTP 400 and the validation error.
4. GET `/api/users/23` — asserts HTTP 404 and an empty JSON object.

The classic `/api/*` demo endpoints used here are documented by ReqRes as usable without an API key. They have a shared daily request limit; keep the suite's request volume low.

Run the API tests only:

```powershell
python -m pytest tests/test_api.py
```

Run UI and API tests together:

```powershell
python -m pytest
```

Note: Reqres is a hosted demo API. Network availability, rate limits, and service-side behavior can affect test execution. A failed request should be inspected before treating it as an application defect.
