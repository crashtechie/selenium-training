# Security Policy

> **⚠️ EDUCATIONAL PROJECT NOTICE**  
> This project is for educational purposes only and is NOT intended for production use. The security practices described here are for learning about security concepts, not for securing production systems.

## Supported Versions

Currently supported versions with security updates:

| Version | Supported          | Note |
| ------- | ------------------ | ---- |
| 0.1.x   | :white_check_mark: | Educational use only |

**Important**: This project should NOT be used in production or corporate environments.

## Reporting a Vulnerability

We take security vulnerabilities seriously. If you discover a security issue, please follow these steps:

### 1. Do Not Open a Public Issue

Please do not report security vulnerabilities through public GitHub issues.

### 2. Report Privately

Send a detailed report to the project maintainers via:
- GitHub Security Advisories (preferred)
- Direct email to project maintainers

### 3. Include in Your Report

- Description of the vulnerability
- Steps to reproduce the issue
- Potential impact
- Suggested fix (if you have one)
- Your contact information

### 4. Response Timeline

- **Initial Response**: Within 48 hours
- **Status Update**: Within 7 days
- **Fix Timeline**: Depends on severity
  - Critical: 1-7 days
  - High: 7-30 days
  - Medium: 30-90 days
  - Low: Best effort

## Security Best Practices

### For Users

#### 1. Credential Management

**DO:**
- Use `.env` files for credentials (never commit them)
- Use strong, unique passwords for test accounts
- Rotate credentials regularly
- Use separate credentials for testing vs production
- Store `.env` files securely with appropriate file permissions

**DON'T:**
- Hardcode credentials in test files
- Commit `.env` files to version control
- Use production credentials in tests
- Share credentials in plain text
- Store credentials in the `secrets` file (deprecated)

#### 2. Web Scraping Ethics

**DO:**
- Respect robots.txt
- Use reasonable rate limiting
- Identify your bot with a user agent
- Only scrape publicly available data
- Review website terms of service

**DON'T:**
- Overwhelm servers with requests
- Scrape personal or sensitive data
- Bypass authentication or paywalls
- Ignore rate limits or blocks

#### 3. Django Security

> **⚠️ Development Configuration Only**  
> The Django configuration in this project uses development settings (DEBUG=True, simple SECRET_KEY, SQLite database). These are NOT suitable for production.

**DO:**
- Keep Django updated to latest stable version
- Use strong SECRET_KEY in production
- Enable HTTPS in production
- Set DEBUG=False in production
- Use ALLOWED_HOSTS properly
- Keep dependencies updated

**DON'T:**
- Use the default SECRET_KEY in production
- Run with DEBUG=True in production
- Expose admin panel publicly without protection
- Use SQLite in production (use PostgreSQL/MySQL)

#### 4. Selenium Security

**DO:**
- Keep Chrome and ChromeDriver updated
- Run tests in isolated environments
- Validate all user inputs
- Use headless mode when possible
- Clean up browser sessions

**DON'T:**
- Run untrusted code in tests
- Store sensitive data in screenshots
- Leave browser sessions open
- Execute arbitrary JavaScript from untrusted sources

### For Contributors

#### Code Review Checklist

- [ ] No hardcoded credentials or secrets
- [ ] Input validation for user-provided data
- [ ] Proper error handling (no sensitive info in errors)
- [ ] Dependencies are up to date
- [ ] No SQL injection vulnerabilities
- [ ] No XSS vulnerabilities
- [ ] Secure file handling
- [ ] Proper authentication checks

#### Dependency Security

```bash
# Check for known vulnerabilities
uv run pip-audit

# Update dependencies
uv sync --upgrade
```

## Known Security Considerations

> **⚠️ Educational Project Limitations**  
> The following security considerations exist because this is an educational project. Do NOT use this project as-is in production.

### 1. Development Server

The Django development server (`runserver`) is **not suitable for production**:
- No security hardening
- Single-threaded
- Serves static files insecurely
- Exposes debug information

**Solution**: Use production WSGI servers (Gunicorn, uWSGI) with nginx/Apache.

### 2. SQLite Database

SQLite is suitable for development but has limitations:
- No concurrent write support
- Limited security features
- File-based (easier to copy/steal)

**Solution**: Use PostgreSQL or MySQL in production.

### 3. Undetected ChromeDriver

The scraper uses `undetected-chromedriver` to bypass bot detection:
- This is a gray area legally
- May violate website terms of service
- Use responsibly and ethically

**Recommendation**: Only scrape websites that permit it, respect rate limits.

### 4. Environment Variables

`.env` files are stored in plain text:
- Readable by anyone with file access
- Not encrypted at rest

**Solutions**:
- Use proper file permissions (chmod 600 .env)
- Use secret management services in production
- Encrypt sensitive values if needed

### 5. Test Data Exposure

Tests may capture screenshots or logs containing sensitive data:
- Screenshots saved to `tests/results/`
- Logs may contain credentials or PII

**Solutions**:
- Add `tests/results/` to `.gitignore` (already done)
- Sanitize logs before sharing
- Use test data, not real user data

## Security Updates

Security updates will be:
1. Released as patch versions (e.g., 0.1.1)
2. Documented in CHANGELOG.md
3. Announced in release notes
4. Tagged with "security" label

## Disclosure Policy

- Vulnerabilities will be disclosed after a fix is available
- Credit will be given to reporters (unless they prefer anonymity)
- CVE IDs will be requested for significant vulnerabilities

## Additional Resources

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [Django Security](https://docs.djangoproject.com/en/stable/topics/security/)
- [Selenium Security](https://www.selenium.dev/documentation/test_practices/discouraged/captchas/)
- [Python Security Best Practices](https://python.readthedocs.io/en/latest/library/security_warnings.html)

## Questions?

For security-related questions that aren't vulnerabilities, open a GitHub issue with the "security" label.

Thank you for helping keep this project secure! 🔒
