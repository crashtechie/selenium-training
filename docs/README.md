# Documentation Index

> **⚠️ EDUCATIONAL & TRAINING PROJECT**  
> This project demonstrates various Selenium techniques for learning and training purposes. It is NOT intended for production or corporate use.

Welcome to the Selenium Training documentation!

## Getting Started

New to the project? Start here:

1. **[Main README](../README.md)** - Project overview and quick start
2. **[Setup Guide](guides/SETUP.md)** - Step-by-step installation instructions
3. **[FAQ](guides/FAQ.md)** - Frequently asked questions

## Documentation Structure

```
docs/
├── README.md                           # This file - documentation index
├── guides/                             # User guides and how-tos
│   ├── SETUP.md                        # Installation and setup
│   ├── FAQ.md                          # Frequently asked questions
│   ├── TROUBLESHOOTING.md              # Problem solving guide
│   └── SECRETS.md                      # Secrets management
├── technical/                          # Technical documentation
│   ├── ARCHITECTURE.md                 # System architecture
│   ├── TESTING.md                      # Testing guide
│   └── SCRAPER.md                      # Web scraper documentation
└── contributing/                       # Contributor documentation
    ├── CONTRIBUTING.md                 # How to contribute
    └── SECURITY.md                     # Security policy
```

## User Guides

### Getting Started

- **[Setup Guide](guides/SETUP.md)** - Complete installation walkthrough
  - Python and uv installation
  - Project setup
  - Django configuration
  - Running your first test

### Help & Support

- **[FAQ](guides/FAQ.md)** - Frequently asked questions
  - General questions
  - Installation issues
  - Django questions
  - Testing questions
  - Scraper questions
  - Performance tips

- **[Troubleshooting](guides/TROUBLESHOOTING.md)** - Solutions to common problems
  - Installation issues
  - Django problems
  - Test execution errors
  - Selenium/WebDriver issues
  - Scraper problems
  - Platform-specific solutions

### Security & Secrets

- **[Secrets Management](guides/SECRETS.md)** - Managing credentials securely
  - Environment variables
  - .env file usage
  - CI/CD secrets
  - Best practices

## Technical Documentation

### Architecture & Design

- **[Architecture](technical/ARCHITECTURE.md)** - System design and structure
  - Project overview
  - Component architecture
  - Technology stack
  - Design patterns
  - Data flow
  - Scalability considerations

### Testing

- **[Testing Guide](technical/TESTING.md)** - Comprehensive testing documentation
  - Writing tests
  - Running tests
  - Test patterns
  - Debugging techniques
  - Page Object Model
  - CI/CD integration
  - Best practices

### Web Scraping

- **[Scraper Documentation](technical/SCRAPER.md)** - Web scraping guide
  - How it works
  - Configuration
  - Anti-detection features
  - Adding new targets
  - Ethical guidelines
  - Legal considerations
  - Performance optimization

- **[robots.txt Compliance](technical/ROBOTS-TXT.md)** - robots.txt handling guide
  - How the scraper respects robots.txt
  - Crawl-delay and request-rate directives
  - Priority system for timing
  - Real-world examples
  - Compliance logging

## Contributing

### How to Contribute

- **[Contributing Guide](contributing/CONTRIBUTING.md)** - Contribution guidelines
  - Code of conduct
  - Reporting bugs
  - Suggesting features
  - Pull request process
  - Code style guidelines
  - Testing requirements
  - Development workflow

### Security

- **[Security Policy](contributing/SECURITY.md)** - Security guidelines
  - Reporting vulnerabilities
  - Supported versions
  - Security best practices
  - Known considerations
  - Credential management

## Version History

- **[Changelog](../CHANGELOG.md)** - Version history and release notes

## Quick Reference

### Common Tasks

**Installation**
```bash
# Clone and setup
git clone <repository-url>
cd Selenium-Training
uv sync
```

**Running Tests**
```bash
# Start Django server (terminal 1)
uv run python backend/manage.py runserver

# Run tests (terminal 2)
uv run pytest tests/e2e/ -v
```

**Running Scraper**
```bash
uv run python SE2-Ores-Scraper.py
```

### External Resources

- [Selenium Documentation](https://www.selenium.dev/documentation/)
- [Django Documentation](https://docs.djangoproject.com/)
- [pytest Documentation](https://docs.pytest.org/)
- [Python Documentation](https://docs.python.org/3/)

### Project Resources

- [GitHub Repository](https://github.com/yourusername/Selenium-Training)
- [Issue Tracker](https://github.com/yourusername/Selenium-Training/issues)
- [Discussions](https://github.com/yourusername/Selenium-Training/discussions)

## Need Help?

1. Check the [FAQ](guides/FAQ.md)
2. Review the [Troubleshooting Guide](guides/TROUBLESHOOTING.md)
3. Search [existing issues](https://github.com/yourusername/Selenium-Training/issues)
4. Create a [new issue](https://github.com/yourusername/Selenium-Training/issues/new)

## Contributing to Documentation

Found an error or want to improve the documentation?

1. Fork the repository
2. Make your changes
3. Submit a pull request

See [Contributing Guide](contributing/CONTRIBUTING.md) for details.

---

**Last Updated**: February 11, 2026  
**Version**: 0.1.0  
**License**: MIT
