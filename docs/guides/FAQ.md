# Frequently Asked Questions (FAQ)

> **⚠️ EDUCATIONAL PROJECT**  
> This project is for learning purposes only. It is NOT intended for production or corporate use.

## General Questions

### Can I use this in production?

**No.** This project is explicitly designed for educational purposes only and should NOT be used in production or corporate environments.

**Why not?**
- Uses development Django settings (DEBUG=True, simple SECRET_KEY)
- SQLite database (not suitable for production)
- No security hardening
- No scalability considerations
- No monitoring or logging infrastructure
- No backup or disaster recovery
- Minimal error handling
- Not tested for production workloads

**What should I use instead?**
- For production Django: Follow [Django deployment checklist](https://docs.djangoproject.com/en/stable/howto/deployment/checklist/)
- For production testing: Use established frameworks like Selenium Grid, BrowserStack, or Sauce Labs
- For production scraping: Use professional services or consult with experienced developers

### What is this project for?

This project serves two purposes:
1. **E2E Testing**: Automated browser testing for Django web applications
2. **Web Scraping**: Extracting ore data from the Space Engineers 2 Wiki

### Do I need both Django and the scraper?

No, they're independent. You can:
- Use only the Django testing framework
- Use only the scraper
- Use both together

### What Python version do I need?

Python 3.13 or higher is required. Check your version:
```bash
python --version
```

### Can I use this on Windows/Mac/Linux?

Yes! The project works on all platforms. Setup instructions are in [SETUP.md](SETUP.md).

## Installation Questions

### Do I need to use uv?

No, but it's recommended. You can use pip instead:
```bash
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
pip install -e .
```

### Why does `uv sync` take so long?

First run downloads all dependencies. Subsequent runs are much faster. uv caches packages for reuse.

### Can I use a different Python version?

The project requires Python 3.13+. To use a different version, update `requires-python` in `pyproject.toml`, but compatibility isn't guaranteed.

### How do I update dependencies?

```bash
# Update all dependencies
uv sync --upgrade

# Update specific package
uv add package-name@latest
```

## Django Questions

### Do I need to know Django to use this?

Not really. The Django app is minimal and mainly serves as a test target. Basic understanding helps but isn't required.

### Can I use this with my existing Django project?

Yes! Copy the test files to your project and adjust the URLs and selectors to match your application.

### Why SQLite instead of PostgreSQL?

SQLite is simpler for development and testing. For production, use PostgreSQL or MySQL.

### How do I reset the database?

```bash
rm backend/db.sqlite3
uv run python backend/manage.py migrate
uv run python backend/manage.py createsuperuser
```

### Can I add my own Django apps?

Absolutely! Add apps to `backend/` and register them in `INSTALLED_APPS` in `settings.py`.

## Testing Questions

### Why Selenium instead of Playwright?

Selenium is more mature and widely adopted. Playwright is newer and faster but has a smaller ecosystem. Both are excellent choices.

### Can I use Firefox instead of Chrome?

Yes! Replace ChromeDriver with GeckoDriver:

```python
from selenium.webdriver import Firefox
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager

driver = Firefox(service=Service(GeckoDriverManager().install()))
```

### How do I run tests in headless mode?

For Chrome:
```python
from selenium.webdriver.chrome.options import Options

options = Options()
options.add_argument('--headless')
driver = webdriver.Chrome(options=options)
```

### Why are my tests failing?

Common causes:
1. Django server not running
2. Wrong credentials in `.env`
3. Chrome/ChromeDriver version mismatch
4. Network issues
5. Selector changes in the application

See [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for detailed solutions.

### How do I debug a failing test?

```python
# Add screenshot on failure
driver.save_screenshot("tests/results/debug.png")

# Print page source
print(driver.page_source)

# Use debugger
import pdb; pdb.set_trace()
```

### Can I run tests in parallel?

Yes, with pytest-xdist:
```bash
uv add --dev pytest-xdist
uv run pytest tests/e2e/ -n 4  # 4 parallel workers
```

### How do I test JavaScript-heavy pages?

Use explicit waits:
```python
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

element = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "dynamic-element"))
)
```

## Scraper Questions

### Why use undetected-chromedriver?

Regular ChromeDriver is easily detected by anti-bot systems. Undetected ChromeDriver bypasses these protections.

### Is web scraping legal?

It depends:
- **Public data**: Generally okay
- **Personal data**: Requires consent
- **Copyrighted content**: May require permission
- **Terms of Service**: Must be respected

Always check the website's `robots.txt` and terms of service.

### Can I scrape other websites?

Yes, but:
1. Check if they have an API (use that instead)
2. Review their terms of service
3. Respect rate limits
4. Only scrape public data
5. Be ethical and responsible

### How do I handle CAPTCHAs?

CAPTCHAs are designed to prevent automation. Options:
1. Use official APIs instead
2. Contact website owner for permission
3. Use CAPTCHA solving services (ethical concerns)
4. Avoid sites with CAPTCHAs

### Why does the scraper get blocked?

Possible reasons:
- Too many requests too quickly
- Bot detection triggered
- IP address blocked
- User agent flagged

Solutions:
- Increase delays between requests
- Use residential proxies (carefully)
- Rotate user agents
- Respect rate limits

### Can I scrape data in parallel?

Yes, but be careful:
```python
from multiprocessing import Pool

with Pool(processes=2) as pool:  # Use 2 workers max
    results = pool.map(scrape_function, urls)
```

**Warning**: Parallel scraping increases server load. Use responsibly!

### How do I save scraped data?

**CSV**:
```python
import csv
with open('output.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerows(data)
```

**JSON**:
```python
import json
with open('output.json', 'w') as f:
    json.dump(data, f, indent=2)
```

**Database**:
```python
import sqlite3
conn = sqlite3.connect('data.db')
cursor = conn.cursor()
cursor.execute("INSERT INTO ores VALUES (?, ?)", (name, mass))
conn.commit()
```

## Environment & Configuration

### What's the difference between .env and .env.example?

- `.env.example`: Template with placeholder values (committed to git)
- `.env`: Your actual credentials (never committed to git)

### How do I change the Django port?

```bash
uv run python backend/manage.py runserver 8080
```

Then update `BASE_URL` in `.env`:
```
BASE_URL=http://localhost:8080
```

### Can I use environment variables instead of .env?

Yes:
```bash
export ADMIN_USERNAME=admin01
export ADMIN_PASSWORD=password1
uv run pytest tests/e2e/
```

### Where should I store production secrets?

Never in `.env` files! Use:
- AWS Secrets Manager
- Azure Key Vault
- HashiCorp Vault
- Environment variables in CI/CD

## Performance Questions

### Why are tests slow?

Common causes:
- Browser startup time (~2-3 seconds)
- Page load time
- Implicit/explicit waits
- Network latency

Optimizations:
- Use headless mode
- Reduce wait times
- Run tests in parallel
- Reuse browser instances

### How can I speed up the scraper?

1. **Reuse browser instance**:
   ```python
   driver = setup_driver()
   for ore in ores:
       scrape_ore(driver, ore)
   driver.quit()
   ```

2. **Disable images**:
   ```python
   prefs = {"profile.managed_default_content_settings.images": 2}
   options.add_experimental_option("prefs", prefs)
   ```

3. **Reduce timeouts**:
   ```python
   driver.implicitly_wait(2)  # Instead of 10
   ```

### How much memory does this use?

Typical usage:
- Chrome instance: ~100-200 MB
- Python process: ~50-100 MB
- Django server: ~50-100 MB

Total: ~200-400 MB per test

## Troubleshooting

### "Connection refused" error

**Cause**: Django server not running

**Solution**:
```bash
# Terminal 1: Start server
uv run python backend/manage.py runserver

# Terminal 2: Run tests
uv run pytest tests/e2e/
```

### "ChromeDriver version mismatch"

**Cause**: Chrome browser and ChromeDriver versions don't match

**Solution**:
```bash
# Update Chrome browser
# Then clear ChromeDriver cache
rm -rf ~/.wdm/

# webdriver-manager will download correct version
```

### "Element not found"

**Cause**: Element doesn't exist or hasn't loaded yet

**Solutions**:
1. Add explicit wait
2. Check selector is correct
3. Verify element is visible
4. Check if element is in iframe

### "ModuleNotFoundError"

**Cause**: Dependencies not installed or wrong environment

**Solution**:
```bash
# Reinstall dependencies
uv sync

# Or activate virtual environment
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate     # Windows
```

### Tests pass locally but fail in CI

Common causes:
1. Different environment variables
2. Timing issues (CI is slower)
3. Missing dependencies
4. Different Chrome version

Solutions:
1. Use same environment variables
2. Increase timeouts in CI
3. Pin dependency versions
4. Use Docker for consistency

## Contributing

### How can I contribute?

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines.

### I found a bug, what should I do?

1. Check if it's already reported in [Issues](../../issues)
2. Try to reproduce it
3. Create a new issue with:
   - Clear description
   - Steps to reproduce
   - Expected vs actual behavior
   - Environment details

### Can I add new features?

Yes! Please:
1. Open an issue to discuss the feature first
2. Fork the repository
3. Create a feature branch
4. Add tests for new functionality
5. Submit a pull request

### How do I run the project's own tests?

```bash
# Run all tests
uv run pytest tests/e2e/ -v

# Run with coverage
uv run pytest tests/e2e/ --cov=backend
```

## Advanced Topics

### Can I use this with Docker?

Yes! Create a `Dockerfile`:

```dockerfile
FROM python:3.13-slim

# Install Chrome
RUN apt-get update && apt-get install -y \
    wget gnupg2 \
    && wget -q -O - https://dl-ssl.google.com/linux/linux_signing_key.pub | apt-key add - \
    && echo "deb http://dl.google.com/linux/chrome/deb/ stable main" >> /etc/apt/sources.list.d/google.list \
    && apt-get update && apt-get install -y google-chrome-stable

# Install uv
RUN pip install uv

WORKDIR /app
COPY . .
RUN uv sync

CMD ["uv", "run", "pytest", "tests/e2e/"]
```

### Can I integrate with CI/CD?

Yes! See examples in [docs/TESTING.md](docs/TESTING.md) for:
- GitHub Actions
- GitLab CI
- Jenkins
- CircleCI

### How do I add custom pytest plugins?

```bash
# Install plugin
uv add --dev pytest-plugin-name

# Configure in pyproject.toml
[tool.pytest.ini_options]
addopts = ["--plugin-option"]
```

### Can I use this with Selenium Grid?

Yes! Configure remote WebDriver:

```python
from selenium import webdriver

driver = webdriver.Remote(
    command_executor='http://selenium-hub:4444/wd/hub',
    options=webdriver.ChromeOptions()
)
```

## Getting Help

### Where can I get help?

1. Check this FAQ
2. Read the [documentation](README.md)
3. Search [existing issues](../../issues)
4. Create a new issue
5. Check [Selenium documentation](https://www.selenium.dev/documentation/)

### How do I report a security issue?

See [SECURITY.md](SECURITY.md) for responsible disclosure process.

### Is there a community chat?

Check the repository for links to:
- Discord server
- Slack workspace
- Discussion forum

## Still Have Questions?

Open an issue with the "question" label, and we'll help you out!
