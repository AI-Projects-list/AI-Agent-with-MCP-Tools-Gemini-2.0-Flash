"""
Example usage of the AI Agent with MCP tools
"""
import asyncio
from agent import AIAgent


async def example_chart_generation():
    """Example: Generate a chart."""
    agent = AIAgent()
    
    task = """Create a bar chart showing monthly sales data:
    - January: 15000
    - February: 18000
    - March: 22000
    - April: 19000
    - May: 25000
    
    Title it 'Monthly Sales 2024' and save as 'sales_chart'"""
    
    result = await agent.execute_task(task)
    print(f"Result: {result}")
    await agent.cleanup()


async def example_dashboard():
    """Example: Create a dashboard with multiple charts."""
    agent = AIAgent()
    
    task = """Create a dashboard with:
    1. A pie chart showing market share: Product A (35%), Product B (45%), Product C (20%)
    2. A line chart showing quarterly revenue: Q1 (50000), Q2 (65000), Q3 (72000), Q4 (85000)
    
    Title the dashboard 'Business Overview 2024' and save as 'business_dashboard'"""
    
    result = await agent.execute_task(task)
    print(f"Result: {result}")
    await agent.cleanup()


async def example_pdf_reading():
    """Example: Read a PDF file."""
    import os
    from pathlib import Path
    
    # Check if example.pdf exists, if not create it
    pdf_path = Path("example.pdf")
    if not pdf_path.exists():
        print("Creating sample PDF file...")
        try:
            from create_sample_pdf import create_sample_pdf
            create_sample_pdf()
        except Exception as e:
            print(f"Could not create sample PDF: {e}")
            print("Please place a PDF file named 'example.pdf' in the project directory")
            return
    
    agent = AIAgent()
    
    # Use absolute path
    absolute_path = str(pdf_path.absolute())
    task = f"Read the PDF file located at '{absolute_path}' and summarize its contents"
    
    result = await agent.execute_task(task)
    print(f"Result: {result}")
    await agent.cleanup()


async def example_email():
    """Example: Send an email."""
    agent = AIAgent()
    
    task = """Send an email to bd.setiawan.tech@gmail.com with:
    - Subject: Weekly Report
    - Body: Here is the weekly sales report. Sales are up 15% compared to last week.
    """
    
    result = await agent.execute_task(task)
    print(f"Result: {result}")
    await agent.cleanup()


async def example_complex_workflow():
    """Example: Complex workflow combining multiple tools."""
    agent = AIAgent()
    
    print("=== Complex Workflow Example ===\n")
    
    # Step 1: Generate a chart
    print("Step 1: Generating sales chart...")
    result1 = await agent.process_query(
        "Create a bar chart showing sales: Jan (15000), Feb (18000), Mar (22000). "
        "Title it 'Q1 Sales' and save as 'q1_sales'"
    )
    print(f"Result: {result1}\n")
    
    # Step 2: Generate a dashboard
    print("Step 2: Creating dashboard...")
    result2 = await agent.process_query(
        "Create a dashboard with a pie chart (A: 40%, B: 35%, C: 25%) "
        "and a line chart (Week1: 100, Week2: 150, Week3: 180). "
        "Title it 'Performance Dashboard' and save as 'performance_dash'"
    )
    print(f"Result: {result2}\n")
    
    # Step 3: Send email with chart attachment
    print("Step 3: Sending email with chart attachment...")
    result3 = await agent.process_query(
        "Send an email to bd.setiawan.tech@gmail.com with subject 'Q1 Report' "
        "and body 'Please find attached the Q1 sales report.' "
        "and attach the file 'outputs/charts/q1_sales.png'"
    )
    print(f"Result: {result3}\n")
    
    await agent.cleanup()


async def example_complete_workflow():
    """Example: Complete workflow - read PDF, create dashboard, send email."""
    import os
    from pathlib import Path
    
    # Ensure example.pdf exists
    pdf_path = Path("example.pdf")
    if not pdf_path.exists():
        print("Creating sample PDF file...")
        try:
            from create_sample_pdf import create_sample_pdf
            create_sample_pdf()
        except Exception as e:
            print(f"Could not create sample PDF: {e}")
            return
    
    agent = AIAgent()
    
    # Example 1: PDF summarization and email
    print("\n=== Workflow 1: PDF Summary Email ===")
    task1 = "Read example.pdf, summarize it, and send the summary to bd.setiawan.tech@gmail.com"
    result1 = await agent.execute_task(task1)
    print(f"\nResult: {result1}\n")
    
    # Example 2: Dashboard creation and email with attachment
    print("\n=== Workflow 2: Dashboard Creation & Email ===")
    task2 = """Create a dashboard with:
    - A bar chart showing Regional Performance: North America (75000), Europe (45000), Asia Pacific (30000)
    - Title it 'Q4 Regional Performance'
    - Save as 'regional_performance'
    Then send it to bd.setiawan.tech@gmail.com with subject 'Q4 Regional Performance Report' and attach the dashboard"""
    
    result2 = await agent.execute_task(task2)
    print(f"\nResult: {result2}")
    await agent.cleanup()


if __name__ == "__main__":
    print("Choose an example to run:")
    print("1. Chart Generation")
    print("2. Dashboard Creation")
    print("3. PDF Reading")
    print("4. Send Email")
    print("5. Complex Workflow (Sequential)")
    print("6. Complete Workflow (Single Request)")
    
    choice = input("\nEnter choice (1-6): ").strip()
    
    if choice == "1":
        asyncio.run(example_chart_generation())
    elif choice == "2":
        asyncio.run(example_dashboard())
    elif choice == "3":
        asyncio.run(example_pdf_reading())
    elif choice == "4":
        asyncio.run(example_email())
    elif choice == "5":
        asyncio.run(example_complex_workflow())
    elif choice == "6":
        asyncio.run(example_complete_workflow())
    else:
        print("Invalid choice")
