# Selenium Training

[![Python Version](https://img.shields.io/badge/python-3.13+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Django](https://img.shields.io/badge/django-6.0.2+-green.svg)](https://www.djangoproject.com/)
[![Selenium](https://img.shields.io/badge/selenium-4.40.0+-orange.svg)](https://www.selenium.dev/)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

An educational project demonstrating different ways Selenium WebDriver can be used for browser automation, testing, and web scraping.

> **⚠️ EDUCATIONAL & TRAINING PURPOSE**  
> This project is designed for learning and training purposes to demonstrate various Selenium techniques. It is NOT intended for production use, corporate environments, or commercial applications. Use at your own risk.

## Quick Start

⚠️ **[READ THE DISCLAIMER FIRST](DISCLAIMER.md)** - Educational use only

See [docs/guides/SETUP.md](docs/guides/SETUP.md) for detailed setup instructions.

📚 **[View All Documentation](DOCUMENTATION.md)** - Quick reference to all docs

## Project Overview

This training project demonstrates various Selenium WebDriver use cases and techniques:

1. **Django E2E Testing**: Learn automated browser testing for Django web applications using Selenium WebDriver and pytest
2. **Web Scraping**: Explore web scraping techniques with Space Engineers 2 Wiki ore data scraper, including anti-detection capabilities
3. **Browser Automation**: Understand different approaches to browser automation and interaction patterns

Version: 0.1.0

## Prerequisites

- Python 3.13+
- Chrome browser (for ChromeDriver)
- uv package manager (recommended) or pip

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Selenium-Training
   ```

2. **Install dependencies**
   ```bash
   uv sync
   ```
   Or with pip:
   ```bash
   pip install -e .
   ```

3. **Run Django migrations**
   ```bash
   uv run python backend/manage.py migrate
   ```

4. **Create Django superuser** (for admin tests)
   ```bash
   uv run python backend/manage.py createsuperuser
   ```

## Running the Application

Start the Django development server:
```bash
uv run python backend/manage.py runserver
```

The application will be available at `http://localhost:8000/`

## Running Tests

**Run all tests:**
```bash
uv run pytest tests/e2e/
```

**Run specific test file:**
```bash
uv run pytest tests/e2e/django_basic.py
```

**Run with verbose output:**
```bash
uv run pytest tests/e2e/ -v
```

**Run specific test function:**
```bash
uv run pytest tests/e2e/django_basic.py::test_server_running
```

## Features

### Django E2E Testing
- Automated browser testing with Chrome WebDriver
- Django admin authentication testing
- User creation and management tests
- Configurable test environment via `.env` files
- pytest integration with HTML reporting

### Web Scraping
- Space Engineers 2 Wiki ore data extraction
- Undetected ChromeDriver for bot detection avoidance
- Selenium Stealth integration
- Random delays to mimic human behavior
- Error logging with timestamps
- CSV output support
- robots.txt compliance checking (respects website policies)
- Educational bot user agent identification
- Compliance logging for transparency

## Project Structure

```
.
├── backend/                 # Django application
│   ├── backend/            # Django project settings
│   ├── manage.py           # Django management script
│   └── db.sqlite3          # SQLite database
├── tests/
│   ├── e2e/                # End-to-end Selenium tests
│   │   └── django_basic.py # Django admin tests
│   ├── conftest.py         # pytest configuration
│   └── results/            # Test results and screenshots
├── scraperesults/          # Scraper output directory
│   └── ores.csv            # Scraped ore data
├── SE2-Ores-Scraper.py     # Space Engineers 2 ore scraper
├── .env.example            # Environment variables template
├── .gitignore              # Git ignore rules
├── pyproject.toml          # Project dependencies and metadata
├── CHANGELOG.md            # Version history
├── README.md               # This file
└── SETUP.md                # Detailed setup guide
```

## Available Tests

### Django E2E Tests (`tests/e2e/django_basic.py`)
- `test_server_running()` - Validates Django server is accessible and homepage loads
- `test_admin_login()` - Tests Django admin login functionality with credentials
- `test_add_user()` - Tests user creation workflow through Django admin

## Running the Scraper

The Space Engineers 2 ore scraper extracts ore mass data from the wiki:

```bash
uv run python SE2-Ores-Scraper.py
```

The scraper will:
- Check robots.txt for permission before scraping
- Navigate to ore pages on spaceengineers2.wiki.gg
- Extract mass data for configured ores (Iron, Copper)
- Use respectful delays between requests (2-10 seconds, more polite than typical 1s crawl-delay)
- Log errors to `logs/scraper_errors-{date}.log`
- Log robots.txt compliance to `logs/robots_compliance-{date}.log`
- Output results to console
- Exit gracefully if scraping is disallowed by robots.txt

**Note**: The Space Engineers 2 Wiki is okay with archiving/scraping as long as you don't flood their network. Our scraper uses 2-10 second delays, which is MORE respectful than their stated 1 second minimum.

### Scraper Configuration

Edit `SE2-Ores-Scraper.py` to modify:
- `ore_type_list` - Add or remove ore types to scrape
- Delay intervals in `time.sleep(random.uniform(1, 10))`
- Output format and destination

## Test Configuration

Tests are configured to:
- Use Chrome browser (headless mode can be configured)
- Connect to `http://localhost:8000/`
- Use implicit waits of 0.5 seconds

## Development

**Add new Django tests:**
Create new test files in `tests/e2e/` with functions prefixed with `test_`

**Modify scraper targets:**
Edit `ore_type_list` in `SE2-Ores-Scraper.py` to add more ore types

**Environment variables:**
Configure credentials and URLs in `.env` file (copy from `.env.example`)

**Django admin credentials:**
Set in `.env` file:
```
ADMIN_USERNAME=admin01
ADMIN_PASSWORD=password1
BASE_URL=http://localhost:8000
```

## Dependencies

Key dependencies (see `pyproject.toml` for full list):
- Django 6.0.2+ - Web framework
- Selenium 4.40.0+ - Browser automation
- pytest 9.0.2+ - Testing framework
- undetected-chromedriver 3.5.5+ - Anti-detection browser driver
- selenium-stealth 1.0.6+ - Stealth mode for scraping
- webdriver-manager 4.0.2+ - Automatic driver management
- python-dotenv 1.0.0+ - Environment variable management

## Troubleshooting

**Connection refused error:**
- Ensure Django server is running on port 8000
- Check `http://localhost:8000/` in your browser
- Verify BASE_URL in `.env` matches your server

**ChromeDriver issues:**
- Ensure Chrome browser is installed
- webdriver-manager should handle driver installation automatically
- Try updating Chrome to the latest version

**Test not collected:**
- Ensure test functions start with `test_`
- Check pytest can find your test files
- Verify you're in the correct directory

**Scraper errors:**
- Check `scraper_errors.log` for detailed error messages
- Verify internet connection and wiki accessibility
- Ensure Chrome browser is installed for headless mode
- Check if wiki structure has changed (may need selector updates)

**Environment variable issues:**
- Ensure `.env` file exists (copy from `.env.example`)
- Check file is in project root directory
- Verify no typos in variable names

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for version history and release notes.

## Documentation

### User Guides
- [Setup Guide](docs/guides/SETUP.md) - Detailed installation instructions
- [FAQ](docs/guides/FAQ.md) - Frequently asked questions
- [Troubleshooting](docs/guides/TROUBLESHOOTING.md) - Common issues and solutions
- [Secrets Management](docs/guides/SECRETS.md) - Managing credentials securely

### Technical Documentation
- [Architecture](docs/technical/ARCHITECTURE.md) - Project design and structure
- [Testing Guide](docs/technical/TESTING.md) - How to write and run tests
- [Scraper Guide](docs/technical/SCRAPER.md) - Web scraping documentation
- [robots.txt Compliance](docs/technical/ROBOTS-TXT.md) - robots.txt handling and examples

### Contributing
- [Contributing Guide](docs/contributing/CONTRIBUTING.md) - How to contribute
- [Security Policy](docs/contributing/SECURITY.md) - Security policy and best practices

### Other
- [Documentation Index](docs/README.md) - Complete documentation overview
- [Changelog](CHANGELOG.md) - Version history and release notes

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass
6. Submit a pull request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Disclaimer

**This project is for educational and training purposes only.**

- ❌ NOT intended for production environments
- ❌ NOT intended for corporate or commercial use
- ❌ NOT production-ready or enterprise-grade
- ✅ Intended for learning Selenium techniques
- ✅ Suitable for training and experimentation
- ✅ Demonstrates various automation patterns
- ✅ Use at your own risk

The authors and contributors are not responsible for any misuse or damages resulting from the use of this software. Always ensure you have proper authorization before testing or scraping any websites.
