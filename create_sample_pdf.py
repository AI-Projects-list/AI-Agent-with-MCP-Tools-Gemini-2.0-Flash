"""
Create a sample PDF for testing
"""
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch

def create_sample_pdf():
    """Create a sample PDF file."""
    filename = "example.pdf"
    
    # Create a canvas
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter
    
    # Page 1
    c.setFont("Helvetica-Bold", 16)
    c.drawString(1*inch, height - 1*inch, "Sample Business Report")
    
    c.setFont("Helvetica", 12)
    c.drawString(1*inch, height - 1.5*inch, "Q4 2024 Sales Summary")
    
    c.setFont("Helvetica", 10)
    y = height - 2*inch
    
    content = [
        "This is a sample PDF document for testing the AI Agent.",
        "",
        "Key Metrics:",
        "- Total Revenue: $150,000",
        "- New Customers: 45",
        "- Customer Satisfaction: 92%",
        "- Average Order Value: $3,333",
        "",
        "Regional Performance:",
        "- North America: $75,000 (50%)",
        "- Europe: $45,000 (30%)",
        "- Asia Pacific: $30,000 (20%)",
        "",
        "Top Products:",
        "1. Product A - $60,000",
        "2. Product B - $45,000",
        "3. Product C - $25,000",
    ]
    
    for line in content:
        c.drawString(1*inch, y, line)
        y -= 0.25*inch
    
    c.showPage()
    
    # Page 2
    c.setFont("Helvetica-Bold", 14)
    c.drawString(1*inch, height - 1*inch, "Future Outlook")
    
    c.setFont("Helvetica", 10)
    y = height - 1.5*inch
    
    page2_content = [
        "Projected Growth for Q1 2025:",
        "",
        "- Expected 15% revenue increase",
        "- Launch of 3 new products",
        "- Expansion into 2 new markets",
        "- Hiring 10 additional team members",
        "",
        "Strategic Initiatives:",
        "1. Digital marketing campaign",
        "2. Customer retention program",
        "3. Supply chain optimization",
        "4. Technology infrastructure upgrade",
    ]
    
    for line in page2_content:
        c.drawString(1*inch, y, line)
        y -= 0.25*inch
    
    c.save()
    print(f"✓ Created sample PDF: {filename}")

if __name__ == "__main__":
    try:
        create_sample_pdf()
    except ImportError:
        print("⚠ reportlab not installed. Creating simple text-based PDF alternative...")
        # Fallback: just note that a real PDF should be used
        print("Please install reportlab: pip install reportlab")
        print("Or place your own example.pdf in the project root directory")
