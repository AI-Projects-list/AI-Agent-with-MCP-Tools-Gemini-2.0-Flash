"""
Quick start script to verify setup
"""
import asyncio
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment
load_dotenv()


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
    
    missing = []
    
    for display_name, import_name in required_packages.items():
        try:
            __import__(import_name)
            print(f"✓ {display_name}")
        except ImportError:
            print(f"✗ {display_name} - MISSING")
            missing.append(display_name)
    
    return len(missing) == 0


def check_env_vars():
    """Check environment variables."""
    required_vars = {
        "GEMINI_API_KEY": "Gemini API key",
        "SMTP_USER": "Email address",
        "SMTP_PASSWORD": "Email password",
    }
    
    all_set = True
    
    for var, description in required_vars.items():
        value = os.getenv(var)
        if value and value != f"your_{var.lower()}_here":
            print(f"✓ {description} configured")
        else:
            print(f"✗ {description} - NOT CONFIGURED")
            all_set = False
    
    return all_set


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


async def test_gemini_connection():
    """Test Gemini API connection."""
    try:
        import google.generativeai as genai
        
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key or api_key == "your_gemini_api_key_here":
            print("✗ Gemini API - Not configured")
            return False
        
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-2.0-flash")
        
        response = model.generate_content("Say 'Hello, I am ready!'")
        print(f"✓ Gemini API - Connected")
        print(f"  Response: {response.text[:50]}...")
        return True
        
    except Exception as e:
        print(f"✗ Gemini API - Error: {str(e)}")
        return False


async def main():
    """Run all checks."""
    print("=" * 60)
    print("AI Agent Setup Verification")
    print("=" * 60)
    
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
    
    print("\n" + "=" * 60)
    print("Setup Summary")
    print("=" * 60)
    
    if deps_ok and env_ok and dirs_ok and gemini_ok:
        print("✓ All checks passed! You're ready to use the AI Agent.")
        print("\nNext steps:")
        print("  1. Run: python agent.py")
        print("  2. Or: python examples.py")
    else:
        print("⚠ Some checks failed. Please address the issues above.")
        print("\nCommon fixes:")
        print("  - Install missing packages: poetry install")
        print("  - Configure .env file with your API keys")
        print("  - Get Gemini API key: https://makersuite.google.com/app/apikey")
    
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
