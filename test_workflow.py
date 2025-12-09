"""
Test the complete workflow: create dashboard and email with attachment
"""
import asyncio
from agent import AIAgent


async def test_dashboard_email():
    """Test creating a dashboard and emailing it with attachment."""
    agent = AIAgent()
    
    print("\n" + "="*60)
    print("Testing: Dashboard Creation + Email with Attachment")
    print("="*60 + "\n")
    
    task = """Create a dashboard showing Q4 2024 Regional Sales:
    - North America: $75,000
    - Europe: $45,000
    - Asia Pacific: $30,000
    
    Title it 'Q4 2024 Regional Sales Dashboard' and save as 'q4_regional_sales'.
    
    Then send it to bd.setiawan.tech@gmail.com with subject 'Q4 Regional Sales Dashboard' 
    and a message explaining the regional performance, and attach the dashboard."""
    
    result = await agent.execute_task(task)
    print(f"\n{'='*60}")
    print("RESULT:")
    print(f"{'='*60}")
    print(result)
    
    await agent.cleanup()


async def test_pdf_summary_email():
    """Test reading PDF and emailing summary."""
    from pathlib import Path
    
    # Ensure PDF exists
    pdf_path = Path("example.pdf")
    if not pdf_path.exists():
        print("Creating sample PDF...")
        try:
            from create_sample_pdf import create_sample_pdf
            create_sample_pdf()
        except Exception as e:
            print(f"Error creating PDF: {e}")
            return
    
    agent = AIAgent()
    
    print("\n" + "="*60)
    print("Testing: PDF Reading + Email with Summary")
    print("="*60 + "\n")
    
    task = """Read the file 'example.pdf' and send a summary to bd.setiawan.tech@gmail.com 
    with subject 'Business Report Summary'"""
    
    result = await agent.execute_task(task)
    print(f"\n{'='*60}")
    print("RESULT:")
    print(f"{'='*60}")
    print(result)
    
    await agent.cleanup()


if __name__ == "__main__":
    print("\nChoose test:")
    print("1. Dashboard + Email with Attachment")
    print("2. PDF Summary + Email")
    print("3. Run Both")
    
    choice = input("\nEnter choice (1-3): ").strip()
    
    if choice == "1":
        asyncio.run(test_dashboard_email())
    elif choice == "2":
        asyncio.run(test_pdf_summary_email())
    elif choice == "3":
        asyncio.run(test_dashboard_email())
        print("\n" + "="*60 + "\n")
        asyncio.run(test_pdf_summary_email())
    else:
        print("Invalid choice")
