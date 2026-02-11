# Managing Secrets in Tests

> **⚠️ EDUCATIONAL PROJECT**  
> This guide demonstrates secret management concepts for learning purposes. For production applications, use enterprise-grade secret management solutions.

This document explains how to securely manage credentials and secrets in your Selenium tests.

## ⚠️ Important: Deprecated `secrets` File

If you have a `secrets` file in your project root, it should be **removed** and replaced with the `.env` approach described below.

**Why?**
- The `secrets` file is not in `.gitignore` and may be accidentally committed
- It doesn't follow standard Python conventions
- The `.env` approach is more secure and widely adopted

**Migration**:
```bash
# Remove the old secrets file
rm secrets

# Use .env instead (already configured)
cp .env.example .env
# Edit .env with your credentials
```

## Current Implementation: Environment Variables

The project uses environment variables to store sensitive credentials. This is the recommended approach for testing.

### Setup

1. **Install dependencies:**
   ```bash
   uv sync
   ```
   This installs `python-dotenv` which loads environment variables from `.env` files.

2. **Create your `.env` file:**
   ```bash
   cp .env.example .env
   ```

3. **Edit `.env` with your actual credentials:**
   ```bash
   # .env file (never commit this!)
   ADMIN_USERNAME=your_admin_username
   ADMIN_PASSWORD=your_secure_password
   TEST_USERNAME=testuser01
   TEST_PASSWORD=your_test_password
   BASE_URL=http://localhost:8000
   ```

4. **The `.env` file is already in `.gitignore`** - it won't be committed to git.

### Usage in Tests

**Method 1: Direct import (current implementation)**
```python
import os
from dotenv import load_dotenv

load_dotenv()

username = os.getenv("ADMIN_USERNAME")
password = os.getenv("ADMIN_PASSWORD")
```

**Method 2: Using pytest fixtures (recommended)**
```python
def test_login(admin_credentials, base_url):
    username = admin_credentials["username"]
    password = admin_credentials["password"]
    # Use in your test...
```

Fixtures are defined in `tests/conftest.py`.

## Alternative Approaches

### Option 1: System Environment Variables

Set environment variables in your shell:

**Linux/macOS:**
```bash
export ADMIN_USERNAME=admin01
export ADMIN_PASSWORD=password1
pytest tests/e2e/
```

**Windows:**
```powershell
$env:ADMIN_USERNAME="admin01"
$env:ADMIN_PASSWORD="password1"
pytest tests/e2e/
```

### Option 2: CI/CD Secrets

For GitHub Actions, GitLab CI, etc., use their secret management:

**GitHub Actions:**
```yaml
- name: Run tests
  env:
    ADMIN_USERNAME: ${{ secrets.ADMIN_USERNAME }}
    ADMIN_PASSWORD: ${{ secrets.ADMIN_PASSWORD }}
  run: pytest tests/e2e/
```

### Option 3: Encrypted Secrets (Advanced)

For highly sensitive environments, use encryption:

**Install cryptography:**
```bash
uv add cryptography
```

**Encrypt secrets:**
```python
from cryptography.fernet import Fernet

# Generate a key (do this once, store securely)
key = Fernet.generate_key()
cipher = Fernet(key)

# Encrypt password
encrypted = cipher.encrypt(b"password1")
print(encrypted)
```

**Decrypt in tests:**
```python
from cryptography.fernet import Fernet
import os

key = os.getenv("ENCRYPTION_KEY")  # Store key separately
cipher = Fernet(key)
password = cipher.decrypt(encrypted_password).decode()
```

### Option 4: Secret Management Services

> **⚠️ Production Use Only**  
> These services are for production environments. This educational project does not require them.

For production environments:
- **AWS Secrets Manager**
- **Azure Key Vault**
- **HashiCorp Vault**
- **Google Secret Manager**

## Best Practices

1. **Never commit secrets to git**
   - Always use `.gitignore` for `.env` files
   - Check with `git status` before committing

2. **Use different credentials for testing**
   - Don't use production credentials in tests
   - Create dedicated test accounts

3. **Rotate credentials regularly**
   - Change passwords periodically
   - Update `.env` file accordingly

4. **Limit access**
   - Only share credentials with team members who need them
   - Use separate credentials per developer if possible

5. **Use `.env.example` for documentation**
   - Commit `.env.example` with placeholder values
   - Team members copy it to create their own `.env`

## Security Checklist

- [ ] `.env` file is in `.gitignore`
- [ ] No hardcoded credentials in test files
- [ ] `.env.example` has placeholder values only
- [ ] Team members know how to set up their `.env` file
- [ ] CI/CD uses secret management features
- [ ] Test credentials are separate from production

## Troubleshooting

**Tests can't find credentials:**
- Ensure `.env` file exists in project root
- Check variable names match exactly (case-sensitive)
- Verify `python-dotenv` is installed: `uv sync`

**`.env` file was committed to git:**
```bash
# Remove from git but keep locally
git rm --cached .env
git commit -m "Remove .env from git"

# If already pushed, consider rotating credentials
```

**Environment variables not loading:**
- Ensure `load_dotenv()` is called before accessing variables
- Check file is named exactly `.env` (not `.env.txt`)
- Verify file is in the project root directory
