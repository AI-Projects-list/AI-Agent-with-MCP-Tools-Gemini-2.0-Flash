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


def ensure_directories():
    """Ensure all required directories exist."""
    dirs = [
        Path("outputs/charts"),
        Path("outputs/pdfs"),
    ]
    
    for dir_path in dirs:
        dir_path.mkdir(parents=True, exist_ok=True)
    
    print("✓ All directories created/verified")


def validate_env_file():
    """Validate that .env file has all required variables."""
    required_vars = [
        "GEMINI_API_KEY",
        "SMTP_HOST",
        "SMTP_PORT",
        "SMTP_USER",
        "SMTP_PASSWORD",
    ]
    
    missing_vars = []
    
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        print("⚠ Warning: Missing environment variables:")
        for var in missing_vars:
            print(f"  - {var}")
        return False
    
    print("✓ All environment variables configured")
    return True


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


def format_tool_response(tool_name: str, result: str) -> str:
    """Format a tool response for display."""
    separator = "=" * 60
    return f"\n{separator}\nTool: {tool_name}\nResult:\n{result}\n{separator}\n"


def save_conversation_log(agent_history: List[Dict[str, str]], filename: str = "conversation_log.json"):
    """Save conversation history to a file."""
    log_path = Path("outputs") / filename
    log_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(log_path, "w", encoding="utf-8") as f:
        json.dump(agent_history, f, indent=2, ensure_ascii=False)
    
    print(f"✓ Conversation saved to {log_path}")


if __name__ == "__main__":
    # Setup utilities
    print("Setting up AI Agent environment...\n")
    
    ensure_directories()
    validate_env_file()
    
    print("\nSample data available:")
    sample = create_sample_data()
    for key, data in sample.items():
        print(f"  - {key}: {list(data.keys())}")
