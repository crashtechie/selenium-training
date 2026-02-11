# Contributing to Selenium Training

> **⚠️ EDUCATIONAL & TRAINING PROJECT**  
> This is an educational project for learning purposes. Contributions should maintain the educational focus and not attempt to make this production-ready.

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing to this project.

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers and help them get started
- Focus on constructive feedback
- Respect differing viewpoints and experiences

## How to Contribute

### Reporting Bugs

Before creating a bug report:
1. Check the [existing issues](../../issues) to avoid duplicates
2. Review the [Troubleshooting Guide](TROUBLESHOOTING.md)
3. Ensure you're using the latest version

When creating a bug report, include:
- Clear, descriptive title
- Steps to reproduce the issue
- Expected vs actual behavior
- Environment details (OS, Python version, browser version)
- Error messages and logs
- Screenshots if applicable

### Suggesting Features

Feature requests are welcome! Please:
1. Check if the feature has already been requested
2. Clearly describe the feature and its use case
3. Explain why it would be useful to most users
4. Consider if it fits the project's scope

### Submitting Changes

#### 1. Fork and Clone

```bash
# Fork the repository on GitHub, then:
git clone https://github.com/YOUR_USERNAME/Selenium-Training.git
cd Selenium-Training
```

#### 2. Set Up Development Environment

```bash
# Install dependencies
uv sync

# Set up pre-commit hooks (if available)
uv run pre-commit install

# Create .env file
cp .env.example .env
```

#### 3. Create a Branch

Use descriptive branch names:
```bash
# For features
git checkout -b feature/add-firefox-support

# For bug fixes
git checkout -b fix/login-timeout-issue

# For documentation
git checkout -b docs/improve-setup-guide
```

#### 4. Make Your Changes

Follow these guidelines:

**Python Code Style:**
- Follow [PEP 8](https://pep8.org/) style guide
- Use 4 spaces for indentation (no tabs)
- Maximum line length: 88 characters (Black formatter default)
- Use meaningful variable and function names
- Add docstrings to all functions, classes, and modules

**Code Example:**
```python
def extract_ore_mass(ore_name: str) -> float:
    """
    Extract ore mass from the wiki page.
    
    Args:
        ore_name: Name of the ore to extract (e.g., "Iron", "Copper")
        
    Returns:
        Mass of the ore in kilograms
        
    Raises:
        ValueError: If ore_name is invalid
        TimeoutError: If page fails to load
    """
    # Implementation here
    pass
```

**Test Requirements:**
- Add tests for new features
- Ensure existing tests still pass
- Aim for meaningful test coverage
- Use descriptive test names

**Commit Messages:**
Follow the [Conventional Commits](https://www.conventionalcommits.org/) format:

```
type(scope): brief description

Longer description if needed

Fixes #123
```

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `test`: Adding or updating tests
- `refactor`: Code refactoring
- `style`: Code style changes (formatting, etc.)
- `chore`: Maintenance tasks

Examples:
```
feat(scraper): add support for Gold ore extraction

fix(tests): resolve admin login timeout issue

docs(readme): update installation instructions for Windows
```

#### 5. Test Your Changes

Before submitting:

```bash
# Run all tests
uv run pytest tests/e2e/ -v

# Run type checking
uv run mypy SE2-Ores-Scraper.py

# Check Django configuration
uv run python backend/manage.py check

# Test the scraper
uv run python SE2-Ores-Scraper.py
```

#### 6. Push and Create Pull Request

```bash
git push origin your-branch-name
```

Then create a Pull Request on GitHub with:
- Clear title describing the change
- Description of what changed and why
- Reference to related issues (e.g., "Fixes #123")
- Screenshots/GIFs for UI changes
- Confirmation that tests pass

### Pull Request Review Process

1. Automated checks will run (if CI is configured)
2. Maintainers will review your code
3. Address any requested changes
4. Once approved, your PR will be merged

## Development Guidelines

### Project Structure

```
.
├── backend/              # Django application
├── tests/e2e/           # End-to-end tests
├── docs/                # Additional documentation
├── SE2-Ores-Scraper.py  # Main scraper script
└── pyproject.toml       # Dependencies
```

### Adding New Tests

Create test files in `tests/e2e/`:

```python
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from dotenv import load_dotenv

load_dotenv()

def test_new_feature():
    """Test description."""
    driver = webdriver.Chrome()
    try:
        # Test implementation
        driver.get("http://localhost:8000")
        assert "Expected Text" in driver.page_source
    finally:
        driver.quit()
```

### Adding New Scraper Features

When adding new ore types or scraping features:

1. Update `ore_type_list` in `SE2-Ores-Scraper.py`
2. Test with a small subset first
3. Add error handling for edge cases
4. Update documentation
5. Consider rate limiting and ethical scraping

### Dependencies

To add new dependencies:

```bash
# Add a new package
uv add package-name

# Add a development dependency
uv add --dev package-name
```

Update `pyproject.toml` and commit the changes.

## Documentation

- Update relevant documentation when making changes
- Keep README.md up to date
- Add docstrings to new functions
- Update CHANGELOG.md for notable changes

## Testing Standards

### Test Naming

```python
def test_feature_behavior():
    """Test that feature behaves correctly under normal conditions."""
    pass

def test_feature_error_handling():
    """Test that feature handles errors gracefully."""
    pass
```

### Test Organization

- One test file per feature area
- Use fixtures for common setup (see `tests/conftest.py`)
- Clean up resources (close browsers, etc.)
- Tests should be independent and repeatable

### Test Coverage

While 100% coverage isn't required, aim for:
- All critical paths tested
- Error handling tested
- Edge cases covered
- Integration points validated

## Questions?

- Check existing [documentation](README.md)
- Review [closed issues](../../issues?q=is%3Aissue+is%3Aclosed)
- Ask in a new issue with the "question" label

## Recognition

Contributors will be recognized in:
- GitHub contributors page
- Release notes for significant contributions
- Project documentation

Thank you for contributing! 🎉
