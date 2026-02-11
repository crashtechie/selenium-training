# Quick Setup Guide

> **⚠️ EDUCATIONAL USE ONLY**  
> This project is for learning and educational purposes. It is NOT intended for production or corporate environments.

This guide will help you get the Selenium testing environment up and running quickly.

## Step 1: Install Python

Ensure you have Python 3.13 or higher installed:
```bash
python --version
```

If not installed, download from [python.org](https://www.python.org/downloads/)

## Step 2: Install uv (Recommended)

uv is a fast Python package manager. Install it:

**Linux/macOS:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows:**
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Or use pip/homebrew as described in the [uv documentation](https://docs.astral.sh/uv/getting-started/installation/)

## Step 3: Clone and Setup Project

```bash
# Clone the repository
git clone <repository-url>
cd Selenium-Training

# Install dependencies
uv sync

# This creates a virtual environment (.venv) and installs all dependencies
```

## Step 4: Setup Environment Variables

Create a `.env` file for your credentials:

```bash
# Copy the example file
cp .env.example .env

# Edit with your actual credentials
# Use your preferred text editor
nano .env
```

The `.env` file should contain:
```
ADMIN_USERNAME=admin01
ADMIN_PASSWORD=password1
TEST_USERNAME=testuser01
TEST_PASSWORD=pa$word01
BASE_URL=http://localhost:8000
```

**Important:** The `.env` file is already in `.gitignore` and won't be committed to git.

## Step 5: Setup Django

```bash
# Run database migrations
uv run python backend/manage.py migrate

# Create a superuser for admin access
uv run python backend/manage.py createsuperuser
```

When prompted, create credentials that match your `.env` file:
- Username: Use the value from `ADMIN_USERNAME` in `.env` (default: `admin01`)
- Email: (optional, can be left blank)
- Password: Use the value from `ADMIN_PASSWORD` in `.env` (default: `password1`)

Note: Django may warn that the password is too simple. Type 'y' to bypass this for development.

## Step 6: Install Chrome Browser

Selenium tests use Chrome browser. Ensure it's installed:
- **Linux:** `sudo apt install google-chrome-stable`
- **macOS:** Download from [google.com/chrome](https://www.google.com/chrome/)
- **Windows:** Download from [google.com/chrome](https://www.google.com/chrome/)

ChromeDriver will be managed automatically by webdriver-manager.

## Step 7: Start Django Server

Open a terminal and start the development server:
```bash
uv run python backend/manage.py runserver
```

Keep this terminal running. The server should be accessible at `http://localhost:8000/`

## Step 8: Run Tests

Open a **new terminal** (keep the server running in the first one):

```bash
# Run all tests
uv run pytest tests/e2e/

# Run specific test
uv run pytest tests/e2e/django_basic.py

# Run with verbose output
uv run pytest tests/e2e/ -v

# Run a specific test function
uv run pytest tests/e2e/django_basic.py::test_server_running
```

## Verification

If everything is set up correctly, you should see:
1. Django server running on port 8000
2. Chrome browser opening automatically during tests
3. Tests passing with green checkmarks

## Common Issues

### "Connection refused" error
**Problem:** Django server is not running  
**Solution:** Start the server in a separate terminal: `uv run python backend/manage.py runserver`

### "collected 0 items"
**Problem:** pytest can't find tests  
**Solution:** Ensure test functions start with `test_` and files are in `tests/e2e/` directory

### ChromeDriver errors
**Problem:** Chrome or ChromeDriver not found  
**Solution:** Install Chrome browser, webdriver-manager should handle the rest automatically

### Import errors
**Problem:** Dependencies not installed  
**Solution:** Run `uv sync` to install all dependencies

### Admin login test fails
**Problem:** Superuser credentials don't match `.env` file  
**Solution:** Ensure the superuser you created matches `ADMIN_USERNAME` and `ADMIN_PASSWORD` in `.env`, or recreate the superuser

### "ModuleNotFoundError"
**Problem:** Running Python without the virtual environment  
**Solution:** Always use `uv run` prefix, or activate the virtual environment first

## Next Steps

- Review available tests in `tests/e2e/django_basic.py`
- Modify test credentials in `.env` if needed
- Add new test cases in the `tests/e2e/` directory
- Try the Space Engineers 2 scraper: `uv run python SE2-Ores-Scraper.py`
- Configure test reports and screenshots as needed
- Set up CI/CD for automated testing

## Alternative: Using pip instead of uv

If you prefer pip:

```bash
# Create virtual environment
python -m venv .venv

# Activate it
source .venv/bin/activate  # Linux/macOS
# or
.venv\Scripts\activate  # Windows

# Install dependencies
pip install -e .
```

Then follow steps 4-7 above, but remove `uv run` prefix from commands.

## Getting Help

- Check the main [README.md](README.md) for more details
- Review test files in `tests/e2e/` for examples
- Consult [Selenium documentation](https://www.selenium.dev/documentation/)
- Check [Django documentation](https://docs.djangoproject.com/)
