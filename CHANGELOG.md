# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.0] - 2026-02-11

### Added
- Initial project setup with Django 6.0.2 backend
- Selenium WebDriver integration for end-to-end testing
- pytest test framework with HTML reporting support
- Space Engineers 2 Wiki ore scraper (`SE2-Ores-Scraper.py`)
  - Automated ore data extraction from spaceengineers2.wiki.gg
  - Support for Iron and Copper ore mass retrieval
  - Undetected ChromeDriver integration for bot detection avoidance
  - Selenium Stealth for enhanced scraping reliability
  - Error logging to file with timestamps
  - robots.txt compliance checking before scraping
  - Automatic robots.txt fetching and parsing
  - robots.txt compliance logging to `logs/robots_compliance-{date}.log`
  - Educational bot user agent identification
  - Graceful exit when scraping is disallowed by robots.txt
  - Enhanced scraper output with step-by-step progress
  - Improved error handling (continues with other ores on individual failures)
  - Crawl-delay directive support (automatically respects specified delays)
  - Request-rate directive support (calculates appropriate delays from rate limits)
  - Smart delay priority system (crawl-delay > request-rate > default)
  - Compliance summary in scraper output showing which directives were respected
- Django admin authentication tests
  - Server connectivity validation
  - Admin login functionality testing
  - User creation workflow testing
- Environment variable configuration support via `.env` files
- Comprehensive setup documentation (SETUP.md)
- Project dependencies managed via pyproject.toml
- Python 3.13+ support with uv package manager integration
- MIT License with educational use restriction
- Comprehensive disclaimer (DISCLAIMER.md)

### Features
- Headless Chrome browser automation
- Implicit wait configuration for dynamic content
- Screenshot capture capability for debugging
- CSV output support for scraped data
- Random delay intervals to mimic human behavior (2-10 seconds, more polite than typical 1s crawl-delay)
- Configurable base URLs and credentials via environment variables
- Scraper checks robots.txt before any scraping activity
- Proper user agent identification for transparency
- Console output with clear sections and status indicators
- Error logging with date in filename for better organization
- Delay calculation respects robots.txt timing directives
- Enhanced logging to track crawl-delay and request-rate compliance
- Scraper explicitly notes when being more respectful than required

### Development Tools
- mypy type checking configuration
- pytest with HTML report generation
- pytest configuration in pyproject.toml for test discovery
- webdriver-manager for automatic ChromeDriver management
- SQLite database for Django backend
- DEFAULT_AUTO_FIELD setting in Django configuration

### Documentation
- Quick start guide in README.md with educational use disclaimer
- Detailed setup instructions in docs/guides/SETUP.md
- Environment variable examples in .env.example with comments
- Project structure overview
- Troubleshooting guide (docs/guides/TROUBLESHOOTING.md)
- Comprehensive FAQ (docs/guides/FAQ.md) with production use warnings
- Contributing guidelines (docs/contributing/CONTRIBUTING.md)
- Security policy (docs/contributing/SECURITY.md) with educational project notices
- Architecture documentation (docs/technical/ARCHITECTURE.md)
- Testing guide (docs/technical/TESTING.md)
- Scraper documentation (docs/technical/SCRAPER.md)
- robots.txt compliance guide (docs/technical/ROBOTS-TXT.md) with real-world examples
- Secrets management guide (docs/guides/SECRETS.md)
- Documentation index (docs/README.md)
- Documentation structure guide (docs/STRUCTURE.md)
- Quick reference card (DOCUMENTATION.md)
- Comprehensive disclaimer (DISCLAIMER.md)
- Organized documentation structure with guides/, technical/, and contributing/ subdirectories
- Educational use disclaimers throughout all documentation

### Important Notices
- **Educational Use Only**: This project is explicitly designed for learning purposes
- **Not Production-Ready**: Not suitable for production, corporate, or commercial use
- **Security Limitations**: Uses development configurations (DEBUG=True, simple SECRET_KEY, SQLite)
- **No Warranties**: Provided "as is" without any warranties for production suitability

### Fixed
- Corrected test file references from `first_script.py` to `django_basic.py`
- Added missing DEFAULT_AUTO_FIELD setting to Django configuration
- Improved pytest test discovery with proper configuration
- Updated directory references to match actual project structure

### Deprecated
- `secrets` file in project root (use `.env` instead)

[0.1.0]: https://github.com/yourusername/Selenium-Training/releases/tag/v0.1.0
