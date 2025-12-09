"""
Test: Read PDF, Summarize, Create Dashboard, Send Email
"""
import asyncio
from pathlib import Path
from agent import AIAgent


async def test_complete_workflow():
    """Test the complete workflow: read PDF, create dashboard, email with both."""
    
    # Ensure PDF exists
    pdf_path = Path("example.pdf")
    if not pdf_path.exists():
        print("Creating sample PDF...")
        try:
            from create_sample_pdf import create_sample_pdf
            create_sample_pdf()
        except Exception as e:
            print(f"Error creating PDF: {e}")
            print("Please ensure example.pdf exists")
            return
    
    agent = AIAgent()
    
    print("\n" + "="*70)
    print("COMPLETE WORKFLOW TEST")
    print("="*70)
    print("\nTask: Read example.pdf, summarize it, create dashboard, and email it")
    print("="*70 + "\n")
    
    task = """Read example.pdf, then create a bar chart dashboard showing the regional performance data (North America: $75,000, Europe: $45,000, Asia Pacific: $30,000) with title 'Regional Sales Dashboard', save as 'regional_sales', and send it to bd.setiawan.tech@gmail.com with the PDF summary in the body"""
    
    result = await agent.execute_task(task)
    
    print("\n" + "="*70)
    print("FINAL RESULT")
    print("="*70)
    print(result)
    print("="*70)
    
    await agent.cleanup()


if __name__ == "__main__":
    asyncio.run(test_complete_workflow())
