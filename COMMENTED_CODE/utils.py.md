# utils.py - Comprehensive Documentation

## 📋 Overview

**Purpose**: Utility functions for environment setup, validation, and helper operations.

**What it does**:
- Validates environment variables
- Creates necessary directories
- Provides sample data for testing
- Formats tool responses
- Saves conversation logs

**Why we use it**:
- Centralized configuration validation
- Prevents "directory not found" errors
- Provides test data without hardcoding
- Reusable utility functions

**Benefits**:
- ✅ One-time setup functions
- ✅ Clear error messages for missing config
- ✅ Sample data for quick testing
- ✅ Logging conversation history

**Trade-offs**:
- ❌ Small module (could be split into multiple files)
- ❌ No advanced validation (just checks existence)

---

## 🔧 Line-by-Line Code Explanation

```python
"""
Utility functions for the AI Agent
"""
import os
from pathlib import Path
from typing import Dict, Any, List
import json
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
```
**What**: Standard imports and load .env  
**Why**: Access environment variables and file operations  
**Path**: Modern Python file path handling  
**json**: For saving conversation logs

```python
def ensure_directories():
    """Ensure all required directories exist."""
    dirs = [
        Path("outputs/charts"),
        Path("outputs/pdfs"),
    ]

    for dir_path in dirs:
        dir_path.mkdir(parents=True, exist_ok=True)

    print("✓ All directories created/verified")
```
**What**: Create output directories if they don't exist  
**Why**: Prevent FileNotFoundError when saving files  
**parents=True**: Create parent directories too  
**exist_ok=True**: Don't fail if already exists  
**Use case**: Run before first chart generation

```python
def validate_env_file():
    """Validate that .env file has all required variables."""
    required_vars = [
        "GEMINI_API_KEY",
        "SMTP_HOST",
        "SMTP_PORT",
        "SMTP_USER",
        "SMTP_PASSWORD",
    ]
```
**What**: List of required environment variables  
**Why**: System won't work without these  
**Critical**: API keys and email credentials

```python
    missing_vars = []

    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)
```
**What**: Check which variables are missing  
**Why**: Report ALL missing vars, not just first  
**os.getenv()**: Returns None if var not set

```python
    if missing_vars:
        print("⚠ Warning: Missing environment variables:")
        for var in missing_vars:
            print(f"  - {var}")
        return False

    print("✓ All environment variables configured")
    return True
```
**What**: Report missing vars and return status  
**Why**: User knows exactly what to fix  
**Return**: False if any missing, True if all present  
**Use case**: Run in setup_check.py

```python
def create_sample_data() -> Dict[str, Any]:
    """Create sample data for testing charts."""
    return {
        "sales_data": {
            "labels": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
            "values": [15000, 18000, 22000, 19000, 25000, 28000],
            "xlabel": "Month",
            "ylabel": "Sales ($)"
        },
        "market_share": {
            "labels": ["Product A", "Product B", "Product C", "Product D"],
            "values": [35, 28, 22, 15]
        },
        "quarterly_revenue": {
            "labels": ["Q1", "Q2", "Q3", "Q4"],
            "values": [120000, 145000, 168000, 195000],
            "xlabel": "Quarter",
            "ylabel": "Revenue ($)"
        }
    }
```
**What**: Provide realistic sample data  
**Why**: Quick testing without writing data JSON  
**Use case**: Testing chart generation  
**Benefit**: Copy-paste ready data structures

```python
def format_tool_response(tool_name: str, result: str) -> str:
    """Format a tool response for display."""
    separator = "=" * 60
    return f"\n{separator}\nTool: {tool_name}\nResult:\n{result}\n{separator}\n"
```
**What**: Pretty-print tool results  
**Why**: Better readability in console  
**Format**: Box around tool name and result  
**Use case**: Debugging tool execution

```python
def save_conversation_log(agent_history: List[Dict[str, str]], filename: str = "conversation_log.json"):
    """Save conversation history to a file."""
    log_path = Path("outputs") / filename
    log_path.parent.mkdir(parents=True, exist_ok=True)

    with open(log_path, "w", encoding="utf-8") as f:
        json.dump(agent_history, f, indent=2, ensure_ascii=False)

    print(f"✓ Conversation saved to {log_path}")
```
**What**: Save chat history to JSON file  
**Why**: Review conversations, debugging, audit trail  
**encoding="utf-8"**: Support international characters  
**indent=2**: Pretty-printed JSON  
**ensure_ascii=False**: Keep unicode characters

```python
if __name__ == "__main__":
    # Setup utilities
    print("Setting up AI Agent environment...\n")

    ensure_directories()
    validate_env_file()

    print("\nSample data available:")
    sample = create_sample_data()
    for key in sample.keys():
        print(f"  - {key}")
```
**What**: Test utilities when run directly  
**Why**: Verify setup is correct  
**How**: Run `python utils.py`  
**Shows**: Directory creation, env validation, sample data

---

## 🎯 Usage Examples

### Setup Check
```python
from utils import ensure_directories, validate_env_file

ensure_directories()  # Create outputs/
if validate_env_file():
    print("Ready to go!")
else:
    print("Fix .env file first")
```

### Sample Data
```python
from utils import create_sample_data

data = create_sample_data()
# Use data["sales_data"] for testing
```

### Save Logs
```python
from utils import save_conversation_log

history = [
    {"role": "user", "content": "Hello"},
    {"role": "assistant", "content": "Hi!"}
]
save_conversation_log(history)
# Saves to outputs/conversation_log.json
```

---

## 📊 Key Functions

| Function | Purpose | When to Use |
|----------|---------|-------------|
| ensure_directories() | Create output folders | Startup, setup |
| validate_env_file() | Check config | Startup, debugging |
| create_sample_data() | Get test data | Testing, examples |
| format_tool_response() | Pretty print | Debugging |
| save_conversation_log() | Archive chats | Audit, review |

---

Simple but essential utilities!
