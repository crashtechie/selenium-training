# Architecture Documentation

> **⚠️ EDUCATIONAL PROJECT**  
> This architecture is designed for learning purposes and is NOT suitable for production or corporate environments.

This document explains the design decisions, architecture, and structure of the Selenium Training project.

## Project Overview

Selenium Training is a dual-purpose educational Python project that demonstrates:
1. **Django E2E Testing Framework** - Automated browser testing for Django applications
2. **Web Scraping Tool** - Space Engineers 2 Wiki data extraction

## Design Philosophy

### Why Django + Selenium?

**Django** provides:
- Rapid web application development
- Built-in admin interface for testing
- ORM for database operations
- Well-documented and stable

**Selenium** provides:
- Real browser automation (not just HTTP requests)
- JavaScript execution support
- Cross-browser compatibility
- Industry-standard testing tool

### Why Separate Concerns?

The project intentionally separates testing and scraping:
- **Different use cases**: Testing validates functionality, scraping extracts data
- **Different requirements**: Testing needs a running server, scraping needs anti-detection
- **Modularity**: Each can be used independently
- **Maintainability**: Easier to understand and modify

## Architecture Components

### 1. Django Backend

```
backend/
├── backend/          # Django project configuration
│   ├── settings.py   # Application settings
│   ├── urls.py       # URL routing
│   ├── wsgi.py       # WSGI entry point
│   └── asgi.py       # ASGI entry point
├── manage.py         # Django management commands
└── db.sqlite3        # SQLite database (development)
```

**Purpose**: Provides a web application to test against

**Key Features**:
- Admin interface at `/admin/`
- SQLite database for development
- Default Django welcome page at `/`

**Design Decisions**:
- **SQLite**: Simple, no setup required, sufficient for testing
- **Minimal apps**: Only built-in Django apps, no custom apps yet
- **Development mode**: DEBUG=True, simple SECRET_KEY (not for production)

### 2. Testing Framework

```
tests/
├── e2e/              # End-to-end tests
│   └── django_basic.py
├── conftest.py       # pytest fixtures and configuration
└── results/          # Test outputs (screenshots, reports)
```

**Purpose**: Automated browser testing of Django application

**Key Components**:

#### conftest.py
- Provides pytest fixtures for common test data
- Loads environment variables
- Centralizes test configuration

#### django_basic.py
- Tests Django admin functionality
- Validates server connectivity
- Tests user creation workflow

**Design Decisions**:
- **pytest over unittest**: More Pythonic, better fixtures, cleaner syntax
- **Fixtures for credentials**: DRY principle, easier to maintain
- **Implicit waits**: Simple timing strategy, sufficient for basic tests
- **Chrome only**: Most common browser, good driver support

### 3. Web Scraper

```
SE2-Ores-Scraper.py   # Main scraper script
scraperesults/        # Output directory
└── ores.csv          # Scraped data
```

**Purpose**: Extract ore data from Space Engineers 2 Wiki

**Key Components**:

#### setup_driver()
- Configures undetected ChromeDriver
- Enables headless mode
- Applies selenium-stealth for anti-detection

#### get_ore_mass()
- Navigates to ore pages
- Extracts mass data using CSS selectors
- Handles timeouts and errors

#### error_logging_to_file()
- Logs errors with timestamps
- Separate from console output
- Helps debug scraping issues

**Design Decisions**:
- **Undetected ChromeDriver**: Bypasses bot detection mechanisms
- **Selenium Stealth**: Additional anti-detection layer
- **Random delays**: Mimics human behavior, avoids rate limiting
- **Headless mode**: Faster, no GUI required
- **Modular functions**: Easy to extend for new ore types

### 4. Configuration Management

```
.env.example          # Template for environment variables
.env                  # Actual credentials (gitignored)
pyproject.toml        # Project metadata and dependencies
```

**Purpose**: Centralized configuration and dependency management

**Design Decisions**:
- **python-dotenv**: Standard Python solution for env vars
- **uv package manager**: Fast, modern alternative to pip
- **pyproject.toml**: PEP 518 standard, single source of truth

## Data Flow

### Testing Flow

```
1. User runs: uv run pytest tests/e2e/
2. pytest discovers tests in tests/e2e/
3. conftest.py loads environment variables
4. Test function executes:
   a. Creates Chrome WebDriver
   b. Navigates to Django server (localhost:8000)
   c. Interacts with page (login, click, etc.)
   d. Asserts expected behavior
   e. Closes browser
5. pytest reports results
```

### Scraping Flow

```
1. User runs: uv run python SE2-Ores-Scraper.py
2. Script initializes:
   a. Sets up undetected ChromeDriver
   b. Applies stealth settings
3. For each ore in ore_type_list:
   a. Constructs URL
   b. Navigates to page
   c. Waits for mass element
   d. Extracts and cleans data
   e. Stores in dictionary
   f. Random delay
4. Outputs results to console
5. Logs any errors to file
```

## Technology Stack

### Core Technologies

| Technology | Version | Purpose |
|------------|---------|---------|
| Python | 3.13+ | Programming language |
| Django | 6.0.2+ | Web framework |
| Selenium | 4.40.0+ | Browser automation |
| pytest | 9.0.2+ | Testing framework |

### Supporting Libraries

| Library | Purpose |
|---------|---------|
| undetected-chromedriver | Anti-detection browser driver |
| selenium-stealth | Additional stealth capabilities |
| webdriver-manager | Automatic driver management |
| python-dotenv | Environment variable loading |
| pytest-html | HTML test reports |

## Design Patterns

### 1. Fixture Pattern (Testing)

```python
@pytest.fixture(scope="session")
def admin_credentials():
    return {
        "username": os.getenv("ADMIN_USERNAME"),
        "password": os.getenv("ADMIN_PASSWORD")
    }
```

**Benefits**:
- Reusable test data
- Centralized configuration
- Easy to modify

### 2. Setup/Teardown Pattern (Testing)

```python
def test_example():
    driver = webdriver.Chrome()  # Setup
    try:
        # Test logic
        pass
    finally:
        driver.quit()  # Teardown
```

**Benefits**:
- Ensures cleanup
- Prevents resource leaks
- Handles exceptions gracefully

### 3. Factory Pattern (Scraper)

```python
def setup_driver():
    opts = uc.ChromeOptions()
    opts.headless = True
    # ... configuration
    return uc.Chrome(options=opts)
```

**Benefits**:
- Encapsulates driver creation
- Consistent configuration
- Easy to modify settings

### 4. Error Handling Pattern

```python
try:
    element = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "target"))
    )
except Exception as e:
    error_logging_to_file(e)
    driver.quit()
    exit(1)
```

**Benefits**:
- Graceful failure
- Error logging
- Resource cleanup

## Scalability Considerations

### Current Limitations

1. **Single-threaded scraping**: Processes ores sequentially
2. **SQLite database**: Not suitable for concurrent writes
3. **No caching**: Repeated requests fetch fresh data
4. **Manual test execution**: No CI/CD integration yet

### Future Improvements

1. **Parallel scraping**: Use multiprocessing or async
2. **Database upgrade**: PostgreSQL for production
3. **Caching layer**: Redis for frequently accessed data
4. **CI/CD pipeline**: Automated testing on commits
5. **API layer**: REST API for scraped data
6. **Monitoring**: Logging, metrics, alerting

## Security Architecture

### Credential Management

```
User Input → .env file → python-dotenv → os.getenv() → Tests
```

**Security Layers**:
1. `.env` in `.gitignore` (not committed)
2. File permissions (user-only read)
3. Environment variable isolation
4. No hardcoded credentials

### Web Scraping Ethics

**Rate Limiting**:
- Random delays between requests (1-10 seconds)
- Sequential processing (not parallel)
- Respectful of server resources

**Transparency**:
- User agent identifies as bot
- Only public data accessed
- No authentication bypass

## Testing Strategy

### Test Levels

1. **E2E Tests** (Current):
   - Full browser automation
   - Tests complete user workflows
   - Validates UI and backend integration

2. **Unit Tests** (Future):
   - Test individual functions
   - Mock external dependencies
   - Fast execution

3. **Integration Tests** (Future):
   - Test component interactions
   - Database operations
   - API endpoints

### Test Organization

```
tests/
├── e2e/              # End-to-end browser tests
├── unit/             # Unit tests (future)
├── integration/      # Integration tests (future)
└── conftest.py       # Shared fixtures
```

## Development Workflow

```
1. Developer makes changes
2. Runs tests locally: pytest tests/e2e/
3. Commits to feature branch
4. Creates pull request
5. CI runs tests (future)
6. Code review
7. Merge to main
8. Deploy (if applicable)
```

## Deployment Architecture (Future)

> **⚠️ WARNING: Educational Example Only**  
> The deployment architecture shown below is for educational purposes to illustrate concepts. This project is NOT designed for production deployment.

```
┌─────────────┐
│   Nginx     │  ← Reverse proxy, static files
└──────┬──────┘
       │
┌──────▼──────┐
│  Gunicorn   │  ← WSGI server
└──────┬──────┘
       │
┌──────▼──────┐
│   Django    │  ← Application
└──────┬──────┘
       │
┌──────▼──────┐
│ PostgreSQL  │  ← Database
└─────────────┘
```

**Note**: If you need a production-ready solution, consider using established frameworks and consulting with experienced DevOps professionals.

## Performance Considerations

### Current Performance

- **Test execution**: ~5-10 seconds per test
- **Scraper speed**: ~10-20 seconds per ore
- **Memory usage**: ~100-200 MB per browser instance

### Optimization Opportunities

1. **Headless mode**: Already implemented for scraper
2. **Parallel tests**: pytest-xdist for concurrent execution
3. **Selective testing**: Run only affected tests
4. **Browser reuse**: Share browser instance across tests
5. **Async scraping**: Use asyncio for concurrent requests

## Maintenance and Monitoring

### Health Checks

- Django: `python manage.py check`
- Tests: `pytest tests/e2e/ --collect-only`
- Dependencies: `uv sync --upgrade`

### Logging

- Scraper errors: `scraper_errors.log`
- Django logs: Console output (development)
- Test results: pytest output, HTML reports

### Monitoring Points

1. Test success rate
2. Test execution time
3. Scraper success rate
4. Error frequency
5. Dependency vulnerabilities

## Conclusion

This architecture balances:
- **Simplicity**: Easy to understand and modify
- **Functionality**: Meets current requirements
- **Extensibility**: Room for future growth
- **Maintainability**: Clear structure and patterns

The modular design allows each component to evolve independently while maintaining a cohesive system.
