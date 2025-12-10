# setup_check.py - Comprehensive Documentation

## 📋 Overview

**Purpose**: Verify that the AI Agent environment is correctly configured before first use.

**What it does**:
- Checks all required Python packages are installed
- Validates environment variables are set
- Creates output directories
- Tests Gemini API connection
- Provides actionable error messages

**Why we use it**:
- Catch configuration issues early
- Prevent cryptic runtime errors
- Guide users to fix problems
- Confidence that system will work

**Benefits**:
- ✅ Comprehensive environment validation
- ✅ Clear pass/fail indicators
- ✅ Helpful fix suggestions
- ✅ One-command verification
- ✅ Auto-creates missing directories

**Trade-offs**:
- ❌ Makes API call to test Gemini (uses quota)
- ❌ Doesn't test SMTP (would send test email)

---

## 🔧 Line-by-Line Code Explanation

```python
"""
Quick start script to verify setup
"""
import asyncio
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment
load_dotenv()
```
**What**: Standard imports and environment loading  
**Why**: Need to check environment variables  
**asyncio**: For testing async Gemini connection

### Check 1: Dependencies

```python
def check_dependencies():
    """Check if all required packages are installed."""
    required_packages = {
        "google.generativeai": "google.generativeai",
        "mcp": "mcp",
        "dotenv": "dotenv",
        "matplotlib": "matplotlib",
        "pandas": "pandas",
        "PyPDF2": "PyPDF2",
        "pdfplumber": "pdfplumber",
    }
```
**What**: Map display names to import names  
**Why**: Some package names differ from import names  
**Example**: Install "python-dotenv" but import "dotenv"

```python
    missing = []

    for display_name, import_name in required_packages.items():
        try:
            __import__(import_name)
            print(f"✓ {display_name}")
        except ImportError:
            print(f"✗ {display_name} - MISSING")
            missing.append(display_name)

    return len(missing) == 0
```
**What**: Try to import each package  
**Why**: Verify installation  
**__import__()**: Programmatic import  
**Return**: True if all present, False if any missing  
**Visual**: ✓ for installed, ✗ for missing

### Check 2: Environment Variables

```python
def check_env_vars():
    """Check environment variables."""
    required_vars = {
        "GEMINI_API_KEY": "Gemini API key",
        "SMTP_USER": "Email address",
        "SMTP_PASSWORD": "Email password",
    }
```
**What**: Critical environment variables  
**Why**: System won't work without these  
**Description**: User-friendly names for error messages

```python
    all_set = True

    for var, description in required_vars.items():
        value = os.getenv(var)
        if value and value != f"your_{var.lower()}_here":
            print(f"✓ {description} configured")
        else:
            print(f"✗ {description} - NOT CONFIGURED")
            all_set = False

    return all_set
```
**What**: Check each variable is set AND not placeholder  
**Why**: Detect both missing and unconfigured vars  
**Smart**: Rejects template values like "your_gemini_api_key_here"  
**Return**: True only if all properly configured

### Check 3: Directories

```python
def check_directories():
    """Check if output directories exist."""
    dirs = [
        Path("outputs/charts"),
        Path("outputs/pdfs"),
    ]

    for dir_path in dirs:
        if dir_path.exists():
            print(f"✓ {dir_path}")
        else:
            print(f"⚠ {dir_path} - Creating...")
            dir_path.mkdir(parents=True, exist_ok=True)
            print(f"  Created {dir_path}")

    return True
```
**What**: Ensure output directories exist  
**Why**: Prevent file save errors  
**Auto-fix**: Creates directories if missing  
**parents=True**: Create parent directories  
**Always returns True**: Auto-fixes issues

### Check 4: Gemini Connection

```python
async def test_gemini_connection():
    """Test Gemini API connection."""
    try:
        import google.generativeai as genai

        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key or api_key == "your_gemini_api_key_here":
            print("✗ Gemini API - Not configured")
            return False
```
**What**: Validate API key and test connection  
**Why**: Catch invalid keys before first real use  
**Check**: Both existence and placeholder value

```python
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-2.0-flash")

        response = model.generate_content("Say 'Hello, I am ready!'")
        print("✓ Gemini API - Connected")
        print(f"  Response: {response.text[:50]}...")
        return True
```
**What**: Make actual API call to verify key works  
**Why**: Invalid keys fail gracefully here, not in production  
**Test prompt**: Simple request to minimize token usage  
**Response**: Show first 50 chars to prove it worked  
**Cost**: ~10 tokens (negligible)

```python
    except Exception as e:
        print(f"✗ Gemini API - Error: {str(e)}")
        return False
```
**What**: Catch API errors (invalid key, network, quota)  
**Why**: Show error without crashing  
**Examples**: "API key not valid", "Quota exceeded"

### Main Function

```python
async def main():
    """Run all checks."""
    print("=" * 60)
    print("AI Agent Setup Verification")
    print("=" * 60)
```
**What**: Run all verification checks  
**Format**: Clear section headers

```python
    print("\n1. Checking Dependencies...")
    print("-" * 60)
    deps_ok = check_dependencies()

    print("\n2. Checking Environment Variables...")
    print("-" * 60)
    env_ok = check_env_vars()

    print("\n3. Checking Directories...")
    print("-" * 60)
    dirs_ok = check_directories()

    print("\n4. Testing Gemini Connection...")
    print("-" * 60)
    gemini_ok = await test_gemini_connection()
```
**What**: Run each check in order  
**Why**: Sequential checks with clear labels  
**Store results**: Use for final summary

```python
    print("\n" + "=" * 60)
    print("Setup Summary")
    print("=" * 60)

    if deps_ok and env_ok and dirs_ok and gemini_ok:
        print("✓ All checks passed! You're ready to use the AI Agent.")
        print("\nNext steps:")
        print("  1. Run: python agent.py")
        print("  2. Or: python examples.py")
```
**What**: Summary of all checks  
**Why**: Clear pass/fail status  
**Success**: Show next steps to run the agent

```python
    else:
        print("⚠ Some checks failed. Please address the issues above.")
        print("\nCommon fixes:")
        print("  - Install missing packages: poetry install")
        print("  - Configure .env file with your API keys")
        print("  - Get Gemini API key: https://makersuite.google.com/app/apikey")

    print("=" * 60)
```
**What**: Failure message with solutions  
**Why**: Tell user exactly how to fix  
**Links**: Direct URL to get API key  
**Actionable**: Specific commands to run

---

## 🎯 Usage

### Run Setup Check
```bash
python setup_check.py
```

### Example Output (Success)
```
============================================================
AI Agent Setup Verification
============================================================

1. Checking Dependencies...
------------------------------------------------------------
✓ google.generativeai
✓ mcp
✓ dotenv
✓ matplotlib
✓ pandas
✓ PyPDF2
✓ pdfplumber

2. Checking Environment Variables...
------------------------------------------------------------
✓ Gemini API key configured
✓ Email address configured
✓ Email password configured

3. Checking Directories...
------------------------------------------------------------
✓ outputs/charts
✓ outputs/pdfs

4. Testing Gemini Connection...
------------------------------------------------------------
✓ Gemini API - Connected
  Response: Hello, I am ready!...

============================================================
Setup Summary
============================================================
✓ All checks passed! You're ready to use the AI Agent.

Next steps:
  1. Run: python agent.py
  2. Or: python examples.py
============================================================
```

### Example Output (Failure)
```
1. Checking Dependencies...
------------------------------------------------------------
✓ google.generativeai
✗ mcp - MISSING
✓ dotenv

2. Checking Environment Variables...
------------------------------------------------------------
✗ Gemini API key - NOT CONFIGURED
✓ Email address configured
✓ Email password configured

============================================================
Setup Summary
============================================================
⚠ Some checks failed. Please address the issues above.

Common fixes:
  - Install missing packages: poetry install
  - Configure .env file with your API keys
  - Get Gemini API key: https://makersuite.google.com/app/apikey
============================================================
```

---

## 📊 Checks Performed

| Check | What | Why | Auto-Fix |
|-------|------|-----|----------|
| Dependencies | Python packages installed | Prevent import errors | No |
| Environment | API keys set | Prevent runtime errors | No |
| Directories | Output folders exist | Prevent file errors | Yes |
| Gemini API | Connection works | Validate API key | No |

---

## 🚀 When to Run

1. **First time setup** - Before using agent
2. **After installing** - Verify installation
3. **Troubleshooting** - Diagnose issues
4. **New environment** - After cloning repo
5. **After updates** - Verify still working

---

## 🔍 Common Issues

| Issue | Cause | Fix |
|-------|-------|-----|
| Missing packages | Not installed | `poetry install` |
| API key not set | Empty .env | Add to .env file |
| API key invalid | Wrong key | Get new key from Google |
| Quota exceeded | Too many requests | Wait or upgrade |
| Network error | No internet | Check connection |

---

Essential first step before using the agent!
