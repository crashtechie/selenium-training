# Testing Guide

> **⚠️ EDUCATIONAL PROJECT**  
> This testing guide is for learning purposes. For production testing, consult professional QA resources and follow industry best practices.

Comprehensive guide to writing, running, and debugging tests in the Selenium Training project.

## Overview

This project uses pytest with Selenium WebDriver for end-to-end browser testing of Django applications.

## Test Structure

```
tests/
├── e2e/                    # End-to-end tests
│   └── django_basic.py     # Django admin tests
├── conftest.py             # Shared fixtures and configuration
└── results/                # Test outputs (screenshots, reports)
```

## Running Tests

### Basic Commands

```bash
# Run all tests
uv run pytest tests/e2e/

# Run specific file
uv run pytest tests/e2e/django_basic.py

# Run specific test
uv run pytest tests/e2e/django_basic.py::test_server_running

# Verbose output
uv run pytest tests/e2e/ -v

# Very verbose (show print statements)
uv run pytest tests/e2e/ -vv -s
```

### Advanced Options

```bash
# Stop on first failure
uv run pytest tests/e2e/ -x

# Run last failed tests
uv run pytest tests/e2e/ --lf

# Show slowest tests
uv run pytest tests/e2e/ --durations=10

# Generate HTML report
uv run pytest tests/e2e/ --html=tests/results/report.html

# Run with coverage
uv run pytest tests/e2e/ --cov=backend --cov-report=html
```

## Writing Tests

### Test Function Basics

```python
def test_feature_name():
    """
    Test description explaining what is being tested.
    """
    # Arrange: Set up test data and environment
    driver = webdriver.Chrome()
    
    try:
        # Act: Perform the action being tested
        driver.get("http://localhost:8000")
        
        # Assert: Verify expected outcome
        assert "Expected Text" in driver.title
    finally:
        # Cleanup: Close resources
        driver.quit()
```

### Test Naming Conventions

**Good names**:
- `test_admin_login_with_valid_credentials()`
- `test_user_creation_workflow()`
- `test_homepage_displays_welcome_message()`

**Bad names**:
- `test1()`
- `test_stuff()`
- `admin_test()`  # Must start with "test_"

### Using Fixtures

#### Available Fixtures (from conftest.py)

```python
def test_with_fixtures(base_url, admin_credentials):
    """Use fixtures for common test data."""
    driver = webdriver.Chrome()
    
    try:
        # Use base_url fixture
        driver.get(f"{base_url}/admin/")
        
        # Use admin_credentials fixture
        username_field = driver.find_element(By.NAME, "username")
        username_field.send_keys(admin_credentials["username"])
        
        password_field = driver.find_element(By.NAME, "password")
        password_field.send_keys(admin_credentials["password"])
        
        # Submit and verify
        driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()
        assert "Site administration" in driver.page_source
    finally:
        driver.quit()
```

#### Creating Custom Fixtures

Add to `tests/conftest.py`:

```python
@pytest.fixture
def chrome_driver():
    """Fixture that provides a Chrome WebDriver instance."""
    driver = webdriver.Chrome()
    driver.implicitly_wait(0.5)
    yield driver
    driver.quit()

# Use in tests
def test_with_driver_fixture(chrome_driver):
    chrome_driver.get("http://localhost:8000")
    assert "Django" in chrome_driver.title
```

### Selenium Best Practices

#### 1. Explicit Waits (Recommended)

```python
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_with_explicit_wait():
    driver = webdriver.Chrome()
    try:
        driver.get("http://localhost:8000/admin/")
        
        # Wait up to 10 seconds for element
        element = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.NAME, "username"))
        )
        element.send_keys("admin01")
    finally:
        driver.quit()
```

#### 2. Implicit Waits (Simple)

```python
def test_with_implicit_wait():
    driver = webdriver.Chrome()
    driver.implicitly_wait(0.5)  # Wait up to 0.5s for elements
    
    try:
        driver.get("http://localhost:8000")
        element = driver.find_element(By.TAG_NAME, "h1")
    finally:
        driver.quit()
```

#### 3. Element Location Strategies

**Priority order** (fastest to slowest):

```python
# 1. ID (fastest, most reliable)
element = driver.find_element(By.ID, "username")

# 2. Name
element = driver.find_element(By.NAME, "username")

# 3. CSS Selector (fast, flexible)
element = driver.find_element(By.CSS_SELECTOR, "input[name='username']")

# 4. Class Name (simple)
element = driver.find_element(By.CLASS_NAME, "login-button")

# 5. XPath (powerful but slower)
element = driver.find_element(By.XPATH, "//input[@name='username']")

# 6. Link Text (for links only)
element = driver.find_element(By.LINK_TEXT, "Click Here")

# 7. Partial Link Text
element = driver.find_element(By.PARTIAL_LINK_TEXT, "Click")

# 8. Tag Name (least specific)
element = driver.find_element(By.TAG_NAME, "input")
```

#### 4. Interacting with Elements

```python
# Text input
element.send_keys("text to type")
element.clear()  # Clear existing text

# Clicking
element.click()

# Dropdown selection
from selenium.webdriver.support.select import Select
select = Select(driver.find_element(By.ID, "dropdown"))
select.select_by_visible_text("Option 1")
select.select_by_value("value1")
select.select_by_index(0)

# Checkboxes and radio buttons
if not element.is_selected():
    element.click()

# Getting element properties
text = element.text
value = element.get_attribute("value")
is_displayed = element.is_displayed()
is_enabled = element.is_enabled()
```

### Test Organization Patterns

#### 1. Page Object Model (Recommended for larger projects)

```python
# pages/admin_page.py
class AdminLoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = "http://localhost:8000/admin/"
    
    def load(self):
        self.driver.get(self.url)
    
    def login(self, username, password):
        self.driver.find_element(By.NAME, "username").send_keys(username)
        self.driver.find_element(By.NAME, "password").send_keys(password)
        self.driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()
    
    def is_logged_in(self):
        return "Site administration" in self.driver.page_source

# tests/e2e/test_admin.py
def test_admin_login():
    driver = webdriver.Chrome()
    try:
        page = AdminLoginPage(driver)
        page.load()
        page.login("admin01", "password1")
        assert page.is_logged_in()
    finally:
        driver.quit()
```

#### 2. Helper Functions

```python
# tests/helpers.py
def login_as_admin(driver, username, password):
    """Helper function to log in as admin."""
    driver.get("http://localhost:8000/admin/")
    driver.find_element(By.NAME, "username").send_keys(username)
    driver.find_element(By.NAME, "password").send_keys(password)
    driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()

# Use in tests
def test_admin_dashboard():
    driver = webdriver.Chrome()
    try:
        login_as_admin(driver, "admin01", "password1")
        # Test dashboard functionality
        assert "Dashboard" in driver.page_source
    finally:
        driver.quit()
```

## Debugging Tests

### 1. Screenshots on Failure

```python
def test_with_screenshot():
    driver = webdriver.Chrome()
    try:
        driver.get("http://localhost:8000")
        # Test logic
        assert False  # Simulate failure
    except AssertionError:
        driver.save_screenshot("tests/results/failure.png")
        raise
    finally:
        driver.quit()
```

### 2. Automatic Screenshots (conftest.py)

```python
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    
    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("chrome_driver")
        if driver:
            screenshot_path = f"tests/results/{item.name}.png"
            driver.save_screenshot(screenshot_path)
            print(f"\nScreenshot saved: {screenshot_path}")
```

### 3. Print Debugging

```python
def test_with_debug_output():
    driver = webdriver.Chrome()
    try:
        driver.get("http://localhost:8000")
        
        # Print page source
        print("\n=== PAGE SOURCE ===")
        print(driver.page_source[:500])  # First 500 chars
        
        # Print current URL
        print(f"\n=== CURRENT URL ===\n{driver.current_url}")
        
        # Print element text
        element = driver.find_element(By.TAG_NAME, "h1")
        print(f"\n=== H1 TEXT ===\n{element.text}")
    finally:
        driver.quit()
```

### 4. Interactive Debugging

```python
def test_with_breakpoint():
    driver = webdriver.Chrome()
    try:
        driver.get("http://localhost:8000")
        
        # Pause execution for inspection
        import pdb; pdb.set_trace()
        
        # Or use breakpoint() in Python 3.7+
        breakpoint()
        
        # Continue with test
        assert True
    finally:
        driver.quit()
```

### 5. Keep Browser Open on Failure

```python
def test_keep_browser_open():
    driver = webdriver.Chrome()
    try:
        driver.get("http://localhost:8000")
        # Test logic
        assert False  # Simulate failure
    except AssertionError:
        input("Press Enter to close browser...")  # Pause
        raise
    finally:
        driver.quit()
```

## Common Test Patterns

### 1. Login Test

```python
def test_admin_login(base_url, admin_credentials):
    driver = webdriver.Chrome()
    try:
        driver.get(f"{base_url}/admin/")
        
        driver.find_element(By.NAME, "username").send_keys(
            admin_credentials["username"]
        )
        driver.find_element(By.NAME, "password").send_keys(
            admin_credentials["password"]
        )
        driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()
        
        assert "Site administration" in driver.page_source
    finally:
        driver.quit()
```

### 2. Form Submission Test

```python
def test_form_submission():
    driver = webdriver.Chrome()
    try:
        driver.get("http://localhost:8000/contact/")
        
        driver.find_element(By.ID, "name").send_keys("John Doe")
        driver.find_element(By.ID, "email").send_keys("john@example.com")
        driver.find_element(By.ID, "message").send_keys("Test message")
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        
        # Wait for success message
        success = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, "success-message"))
        )
        assert "Thank you" in success.text
    finally:
        driver.quit()
```

### 3. Navigation Test

```python
def test_navigation():
    driver = webdriver.Chrome()
    try:
        driver.get("http://localhost:8000")
        
        # Click navigation link
        driver.find_element(By.LINK_TEXT, "About").click()
        
        # Verify URL changed
        assert "/about/" in driver.current_url
        
        # Verify page content
        assert "About Us" in driver.page_source
    finally:
        driver.quit()
```

### 4. Data-Driven Test

```python
import pytest

@pytest.mark.parametrize("username,password,expected", [
    ("admin01", "password1", True),   # Valid credentials
    ("admin01", "wrong", False),      # Wrong password
    ("invalid", "password1", False),  # Wrong username
])
def test_login_scenarios(username, password, expected):
    driver = webdriver.Chrome()
    try:
        driver.get("http://localhost:8000/admin/")
        
        driver.find_element(By.NAME, "username").send_keys(username)
        driver.find_element(By.NAME, "password").send_keys(password)
        driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()
        
        is_logged_in = "Site administration" in driver.page_source
        assert is_logged_in == expected
    finally:
        driver.quit()
```

## Test Configuration

### pytest.ini Options

Add to `pyproject.toml`:

```toml
[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py", "*_test.py", "django_*.py"]
python_functions = ["test_*"]
addopts = [
    "-v",
    "--strict-markers",
    "--tb=short",
    "--html=tests/results/report.html",
    "--self-contained-html",
]
markers = [
    "slow: marks tests as slow (deselect with '-m \"not slow\"')",
    "integration: marks tests as integration tests",
    "smoke: marks tests as smoke tests",
]
```

### Using Markers

```python
import pytest

@pytest.mark.slow
def test_slow_operation():
    """This test takes a long time."""
    pass

@pytest.mark.smoke
def test_critical_feature():
    """Critical functionality that must work."""
    pass

# Run only smoke tests
# uv run pytest -m smoke

# Skip slow tests
# uv run pytest -m "not slow"
```

## Continuous Integration

### GitHub Actions Example

Create `.github/workflows/tests.yml`:

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.13'
    
    - name: Install uv
      run: curl -LsSf https://astral.sh/uv/install.sh | sh
    
    - name: Install dependencies
      run: uv sync
    
    - name: Run Django migrations
      run: uv run python backend/manage.py migrate
    
    - name: Create superuser
      run: |
        echo "from django.contrib.auth import get_user_model; User = get_user_model(); User.objects.create_superuser('admin01', 'admin@example.com', 'password1')" | uv run python backend/manage.py shell
    
    - name: Start Django server
      run: uv run python backend/manage.py runserver &
      
    - name: Wait for server
      run: sleep 5
    
    - name: Run tests
      run: uv run pytest tests/e2e/ -v
      env:
        ADMIN_USERNAME: admin01
        ADMIN_PASSWORD: password1
        BASE_URL: http://localhost:8000
    
    - name: Upload test results
      if: always()
      uses: actions/upload-artifact@v3
      with:
        name: test-results
        path: tests/results/
```

## Performance Testing

### Measuring Test Duration

```python
import time

def test_performance():
    start_time = time.time()
    
    driver = webdriver.Chrome()
    try:
        driver.get("http://localhost:8000")
        # Test operations
    finally:
        driver.quit()
    
    duration = time.time() - start_time
    print(f"\nTest duration: {duration:.2f} seconds")
    
    # Assert performance requirement
    assert duration < 5.0, f"Test took too long: {duration:.2f}s"
```

### Parallel Test Execution

```bash
# Install pytest-xdist
uv add --dev pytest-xdist

# Run tests in parallel (4 workers)
uv run pytest tests/e2e/ -n 4
```

## Troubleshooting

### Tests Not Collected

**Problem**: `collected 0 items`

**Solutions**:
- Ensure test functions start with `test_`
- Check file names match pattern (`test_*.py`)
- Verify you're in the correct directory
- Check `pyproject.toml` configuration

### Element Not Found

**Problem**: `NoSuchElementException`

**Solutions**:
- Add explicit wait
- Check selector is correct
- Verify element is visible
- Check if element is in iframe

### Stale Element Reference

**Problem**: `StaleElementReferenceException`

**Solution**:
```python
# Re-locate element after page change
element = driver.find_element(By.ID, "button")
element.click()
# Page changes
element = driver.find_element(By.ID, "button")  # Re-locate
```

### Test Timeout

**Problem**: Test hangs indefinitely

**Solutions**:
- Add timeouts to waits
- Check if server is running
- Verify network connectivity
- Use pytest timeout plugin

## Best Practices

1. **Keep tests independent**: Each test should run in isolation
2. **Use descriptive names**: Test names should explain what they test
3. **One assertion per test**: Focus on testing one thing
4. **Clean up resources**: Always close browsers
5. **Use fixtures**: Avoid code duplication
6. **Test edge cases**: Not just happy paths
7. **Keep tests fast**: Slow tests won't be run
8. **Document complex tests**: Add comments explaining why
9. **Use explicit waits**: More reliable than implicit waits
10. **Version control test data**: Keep test data in repository

## Resources

- [pytest Documentation](https://docs.pytest.org/)
- [Selenium Python Docs](https://selenium-python.readthedocs.io/)
- [Selenium Best Practices](https://www.selenium.dev/documentation/test_practices/)
- [Page Object Model](https://www.selenium.dev/documentation/test_practices/encouraged/page_object_models/)
