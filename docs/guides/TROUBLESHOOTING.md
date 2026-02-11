# Troubleshooting Guide

> **⚠️ EDUCATIONAL PROJECT**  
> This troubleshooting guide is for learning purposes. For production issues, consult professional support resources.

Comprehensive solutions to common issues in the Selenium Training project.

## Table of Contents

- [Installation Issues](#installation-issues)
- [Django Issues](#django-issues)
- [Test Execution Issues](#test-execution-issues)
- [Selenium/WebDriver Issues](#seleniumwebdriver-issues)
- [Scraper Issues](#scraper-issues)
- [Environment & Configuration Issues](#environment--configuration-issues)
- [Platform-Specific Issues](#platform-specific-issues)

## Installation Issues

### uv command not found

**Error**: `bash: uv: command not found`

**Cause**: uv is not installed or not in PATH

**Solution**:

**Linux/macOS**:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
source $HOME/.cargo/env  # Add to PATH
```

**Windows**:
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Verify installation**:
```bash
uv --version
```

### Dependencies fail to install

**Error**: Various installation errors during `uv sync`

**Causes**:
- Network issues
- Incompatible Python version
- Missing system dependencies

**Solutions**:

1. **Check Python version**:
   ```bash
   python --version  # Should be 3.13+
   ```

2. **Clear cache and retry**:
   ```bash
   uv cache clean
   uv sync
   ```

3. **Install system dependencies** (Linux):
   ```bash
   sudo apt-get update
   sudo apt-get install python3-dev build-essential
   ```

4. **Use pip as fallback**:
   ```bash
   pip install -e .
   ```

### Permission denied errors

**Error**: `Permission denied` during installation

**Cause**: Insufficient permissions

**Solution**:

**Don't use sudo with uv**:
```bash
# Wrong
sudo uv sync

# Right
uv sync
```

**Fix file permissions**:
```bash
chmod -R u+w .venv/
```

## Django Issues

### "Connection refused" when running tests

**Error**: `ConnectionRefusedError: [Errno 111] Connection refused`

**Cause**: Django development server is not running

**Solution**:

1. **Start Django server** (in separate terminal):
   ```bash
   uv run python backend/manage.py runserver
   ```

2. **Verify server is running**:
   ```bash
   curl http://localhost:8000
   # Or open in browser
   ```

3. **Check port availability**:
   ```bash
   # Linux/Mac
   lsof -i :8000
   
   # Windows
   netstat -ano | findstr :8000
   ```

4. **Use different port if 8000 is taken**:
   ```bash
   uv run python backend/manage.py runserver 8080
   ```
   
   Update `.env`:
   ```
   BASE_URL=http://localhost:8080
   ```

### Database migration errors

**Error**: `django.db.utils.OperationalError: no such table`

**Cause**: Database migrations haven't been run

**Solution**:
```bash
# Run migrations
uv run python backend/manage.py migrate

# If that fails, reset database
rm backend/db.sqlite3
uv run python backend/manage.py migrate
```

### Admin login fails in tests

**Error**: Test fails at admin login step

**Causes**:
1. Superuser not created
2. Credentials don't match `.env` file
3. Wrong URL

**Solutions**:

1. **Create superuser**:
   ```bash
   uv run python backend/manage.py createsuperuser
   ```
   Use credentials from `.env` file

2. **Verify credentials**:
   ```bash
   cat .env | grep ADMIN
   ```

3. **Test login manually**:
   - Open `http://localhost:8000/admin/`
   - Try logging in with credentials
   - If it works manually, check test code

4. **Reset superuser password**:
   ```bash
   uv run python backend/manage.py changepassword admin01
   ```

### SECRET_KEY warning

**Warning**: `You're using the default SECRET_KEY`

**Cause**: Using default SECRET_KEY (fine for development)

**Solution** (for production only):
```python
# backend/backend/settings.py
import os
from django.core.management.utils import get_random_secret_key

SECRET_KEY = os.getenv('SECRET_KEY', get_random_secret_key())
```

## Test Execution Issues

### "collected 0 items"

**Error**: pytest doesn't find any tests

**Causes**:
1. Test functions don't start with `test_`
2. Test files don't match pattern
3. Wrong directory
4. pytest configuration issue

**Solutions**:

1. **Check test function names**:
   ```python
   # Wrong
   def admin_login():
       pass
   
   # Right
   def test_admin_login():
       pass
   ```

2. **Check file names**:
   ```bash
   # Should be one of:
   test_*.py
   *_test.py
   django_*.py  # If configured in pyproject.toml
   ```

3. **Verify directory**:
   ```bash
   pwd  # Should be project root
   ls tests/e2e/  # Should show test files
   ```

4. **Run with explicit path**:
   ```bash
   uv run pytest tests/e2e/django_basic.py -v
   ```

5. **Check pytest configuration**:
   ```bash
   uv run pytest --collect-only
   ```

### Tests hang indefinitely

**Symptom**: Test starts but never completes

**Causes**:
1. Waiting for element that never appears
2. Page never loads
3. Infinite loop in code

**Solutions**:

1. **Add timeout to waits**:
   ```python
   from selenium.webdriver.support.ui import WebDriverWait
   
   element = WebDriverWait(driver, 10).until(  # 10 second timeout
       EC.presence_of_element_located((By.ID, "element"))
   )
   ```

2. **Set page load timeout**:
   ```python
   driver.set_page_load_timeout(30)  # 30 seconds
   ```

3. **Use pytest timeout plugin**:
   ```bash
   uv add --dev pytest-timeout
   uv run pytest tests/e2e/ --timeout=60
   ```

4. **Debug with print statements**:
   ```python
   print("Before navigation")
   driver.get(url)
   print("After navigation")
   ```

### Tests fail intermittently

**Symptom**: Tests pass sometimes, fail other times

**Causes**:
1. Race conditions
2. Timing issues
3. Network latency
4. Shared state between tests

**Solutions**:

1. **Use explicit waits**:
   ```python
   # Instead of implicit wait
   driver.implicitly_wait(0.5)
   
   # Use explicit wait
   WebDriverWait(driver, 10).until(
       EC.element_to_be_clickable((By.ID, "button"))
   )
   ```

2. **Increase timeouts**:
   ```python
   WebDriverWait(driver, 20).until(...)  # Increase from 10
   ```

3. **Ensure test independence**:
   ```python
   def test_example():
       driver = webdriver.Chrome()  # New instance each test
       try:
           # Test code
           pass
       finally:
           driver.quit()  # Clean up
   ```

4. **Add retry logic**:
   ```python
   import pytest
   
   @pytest.mark.flaky(reruns=3)
   def test_flaky():
       pass
   ```

## Selenium/WebDriver Issues

### ChromeDriver version mismatch

**Error**: `SessionNotCreatedException: session not created: This version of ChromeDriver only supports Chrome version X`

**Cause**: Chrome browser and ChromeDriver versions don't match

**Solutions**:

1. **Update Chrome browser**:
   - **Linux**: `sudo apt update && sudo apt upgrade google-chrome-stable`
   - **macOS**: Update through App Store or download from google.com/chrome
   - **Windows**: Chrome auto-updates, or download from google.com/chrome

2. **Clear ChromeDriver cache**:
   ```bash
   rm -rf ~/.wdm/
   ```

3. **Reinstall webdriver-manager**:
   ```bash
   uv sync --reinstall
   ```

4. **Manually specify ChromeDriver version**:
   ```python
   from webdriver_manager.chrome import ChromeDriverManager
   
   service = Service(ChromeDriverManager(version="120.0.6099.109").install())
   driver = webdriver.Chrome(service=service)
   ```

### Element not found

**Error**: `NoSuchElementException: Unable to locate element`

**Causes**:
1. Element doesn't exist
2. Element hasn't loaded yet
3. Wrong selector
4. Element in iframe

**Solutions**:

1. **Add explicit wait**:
   ```python
   element = WebDriverWait(driver, 10).until(
       EC.presence_of_element_located((By.ID, "element-id"))
   )
   ```

2. **Verify selector**:
   ```python
   # Print page source to debug
   print(driver.page_source)
   
   # Save screenshot
   driver.save_screenshot("debug.png")
   ```

3. **Try different selector**:
   ```python
   # Try multiple strategies
   try:
       element = driver.find_element(By.ID, "element-id")
   except NoSuchElementException:
       element = driver.find_element(By.CSS_SELECTOR, ".element-class")
   ```

4. **Check for iframe**:
   ```python
   # Switch to iframe
   driver.switch_to.frame("iframe-name")
   element = driver.find_element(By.ID, "element-id")
   driver.switch_to.default_content()  # Switch back
   ```

### Stale element reference

**Error**: `StaleElementReferenceException: stale element reference`

**Cause**: Element was found but page changed before interaction

**Solution**:
```python
# Re-locate element after page change
def find_and_click(driver, by, value):
    element = driver.find_element(by, value)
    element.click()

# Or use explicit wait
element = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "button"))
)
element.click()
```

### Chrome crashes or becomes unresponsive

**Symptom**: Browser crashes during test execution

**Causes**:
1. Memory issues
2. Too many browser instances
3. Chrome bug

**Solutions**:

1. **Ensure browsers are closed**:
   ```python
   def test_example():
       driver = webdriver.Chrome()
       try:
           # Test code
           pass
       finally:
           driver.quit()  # Always close
   ```

2. **Add Chrome options**:
   ```python
   options = Options()
   options.add_argument('--no-sandbox')
   options.add_argument('--disable-dev-shm-usage')
   options.add_argument('--disable-gpu')
   driver = webdriver.Chrome(options=options)
   ```

3. **Increase system resources**:
   ```bash
   # Linux: Increase shared memory
   sudo mount -o remount,size=2G /dev/shm
   ```

## Scraper Issues

### Scraper gets blocked

**Symptom**: Scraper works initially then stops

**Causes**:
1. Rate limiting
2. IP blocked
3. Bot detection triggered

**Solutions**:

1. **Increase delays**:
   ```python
   time.sleep(random.uniform(5, 15))  # Longer delays
   ```

2. **Check robots.txt**:
   ```bash
   curl https://spaceengineers2.wiki.gg/robots.txt
   ```

3. **Rotate user agents**:
   ```python
   user_agents = [
       "Mozilla/5.0 (Windows NT 10.0; Win64; x64)...",
       "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)...",
   ]
   opts.add_argument(f"user-agent={random.choice(user_agents)}")
   ```

4. **Use proxies** (advanced):
   ```python
   opts.add_argument(f'--proxy-server={proxy}')
   ```

### Timeout waiting for element

**Error**: `TimeoutException: Message: Timeout waiting for element`

**Causes**:
1. Page loads slowly
2. Element selector changed
3. Network issues

**Solutions**:

1. **Increase timeout**:
   ```python
   element = WebDriverWait(driver, 20).until(  # Increase from 10
       EC.presence_of_element_located((By.CLASS_NAME, "druid-row-mass"))
   )
   ```

2. **Check if page loaded**:
   ```python
   print(f"Current URL: {driver.current_url}")
   print(f"Page title: {driver.title}")
   driver.save_screenshot("page.png")
   ```

3. **Update selectors**:
   - Inspect the wiki page
   - Find new class names or IDs
   - Update selectors in code

### Scraper returns incorrect data

**Symptom**: Extracted data doesn't match wiki

**Causes**:
1. Wrong selector
2. Data format changed
3. Extracting wrong element

**Solutions**:

1. **Debug extraction**:
   ```python
   mass_element = driver.find_element(By.CLASS_NAME, "druid-data-mass")
   print(f"Raw text: {mass_element.text}")
   print(f"HTML: {mass_element.get_attribute('outerHTML')}")
   ```

2. **Save page source**:
   ```python
   with open("page_source.html", "w") as f:
       f.write(driver.page_source)
   ```

3. **Verify regex pattern**:
   ```python
   mass_text = "7.5 kg"
   mass_clean = re.sub(r'[^\d.]', '', mass_text)
   print(f"Cleaned: {mass_clean}")  # Should be "7.5"
   ```

## Environment & Configuration Issues

### .env file not found

**Error**: Environment variables not loading

**Causes**:
1. `.env` file doesn't exist
2. File in wrong location
3. File named incorrectly

**Solutions**:

1. **Create .env file**:
   ```bash
   cp .env.example .env
   ```

2. **Verify location**:
   ```bash
   ls -la .env  # Should be in project root
   ```

3. **Check file name**:
   ```bash
   # Wrong
   .env.txt
   env
   
   # Right
   .env
   ```

4. **Verify loading**:
   ```python
   from dotenv import load_dotenv
   import os
   
   load_dotenv()
   print(os.getenv("ADMIN_USERNAME"))  # Should print value
   ```

### Environment variables not working

**Symptom**: Tests use default values instead of .env values

**Causes**:
1. `.env` not loaded
2. Typo in variable name
3. Wrong file encoding

**Solutions**:

1. **Ensure load_dotenv() is called**:
   ```python
   from dotenv import load_dotenv
   load_dotenv()  # Must be before os.getenv()
   ```

2. **Check variable names** (case-sensitive):
   ```bash
   # .env file
   ADMIN_USERNAME=admin01  # Not Admin_Username
   ```

3. **Verify file encoding** (should be UTF-8):
   ```bash
   file .env  # Should show "UTF-8 Unicode text"
   ```

4. **Use absolute path**:
   ```python
   from pathlib import Path
   load_dotenv(Path(__file__).parent / ".env")
   ```

## Platform-Specific Issues

### Linux Issues

#### Chrome not found

**Error**: `WebDriverException: chrome not reachable`

**Solution**:
```bash
# Install Chrome
wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb
sudo dpkg -i google-chrome-stable_current_amd64.deb
sudo apt-get install -f
```

#### Permission issues with Chrome

**Error**: `Permission denied` when running Chrome

**Solution**:
```bash
# Add --no-sandbox flag
options = Options()
options.add_argument('--no-sandbox')
driver = webdriver.Chrome(options=options)
```

### macOS Issues

#### ChromeDriver blocked by security

**Error**: "ChromeDriver cannot be opened because the developer cannot be verified"

**Solution**:
```bash
# Remove quarantine attribute
xattr -d com.apple.quarantine /path/to/chromedriver

# Or allow in System Preferences
# System Preferences > Security & Privacy > Allow
```

#### Python version issues

**Error**: Wrong Python version

**Solution**:
```bash
# Use pyenv to manage Python versions
brew install pyenv
pyenv install 3.13.0
pyenv local 3.13.0
```

### Windows Issues

#### Path issues

**Error**: Commands not found

**Solution**:
```powershell
# Add Python to PATH
# System Properties > Environment Variables > Path
# Add: C:\Users\YourName\AppData\Local\Programs\Python\Python313
```

#### Line ending issues

**Error**: `^M` characters in files

**Solution**:
```bash
# Configure git
git config --global core.autocrlf true

# Convert existing files
dos2unix filename
```

#### PowerShell execution policy

**Error**: "cannot be loaded because running scripts is disabled"

**Solution**:
```powershell
# Run as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## Getting More Help

### Enable Debug Logging

```python
import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

logger.debug("Debug message")
```

### Collect Diagnostic Information

```bash
# Python version
python --version

# uv version
uv --version

# Chrome version
google-chrome --version  # Linux
# Or check in browser: chrome://version

# Installed packages
uv pip list

# System information
uname -a  # Linux/Mac
systeminfo  # Windows
```

### Create Minimal Reproduction

When reporting issues:

1. **Simplify the problem**:
   ```python
   # Minimal test case
   def test_minimal():
       driver = webdriver.Chrome()
       driver.get("http://localhost:8000")
       print(driver.title)
       driver.quit()
   ```

2. **Include environment details**:
   - OS and version
   - Python version
   - Chrome version
   - Error message
   - Steps to reproduce

3. **Share relevant code**:
   - Test code
   - Configuration files
   - Error logs

### Still Stuck?

1. Check [FAQ.md](FAQ.md)
2. Search [existing issues](../../issues)
3. Create a new issue with:
   - Clear description
   - Steps to reproduce
   - Expected vs actual behavior
   - Environment details
   - Error messages and logs

We're here to help! 🚀
