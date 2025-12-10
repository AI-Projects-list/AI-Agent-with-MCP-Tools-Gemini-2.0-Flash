# create_sample_pdf.py - Comprehensive Documentation

## 📋 Overview

**Purpose**: Generate a sample PDF file for testing the PDF reading functionality.

**What it does**:
- Creates a 2-page PDF document
- Includes realistic business report content
- Uses reportlab library for PDF generation
- Saves as "example.pdf" in project root

**Why we use it**:
- Testing PDF reading tool without manual file creation
- Provides consistent test data
- Demonstrates PDF structure the agent can parse

**Benefits**:
- ✅ One-command PDF creation
- ✅ Realistic business data (sales, metrics)
- ✅ Multi-page testing
- ✅ No manual PDF creation needed

**Trade-offs**:
- ❌ Requires reportlab library
- ❌ Simple layout (not complex tables/images)
- ❌ Fixed content (not customizable)

---

## 🔧 Line-by-Line Code Explanation

```python
"""
Create a sample PDF for testing
"""
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
```
**What**: Import reportlab PDF generation library  
**Why**: Professional PDF creation in Python  
**letter**: US Letter page size (8.5x11 inches)  
**canvas**: Low-level PDF drawing  
**inch**: Unit conversion (1 inch = 72 points)

```python
def create_sample_pdf():
    """Create a sample PDF file."""
    filename = "example.pdf"
```
**What**: Main function to generate PDF  
**filename**: Always creates "example.pdf"  
**Location**: Current working directory

```python
    # Create a canvas
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter
```
**What**: Initialize PDF canvas  
**Why**: Canvas is drawing surface for PDF  
**pagesize=letter**: 8.5x11 inch pages  
**width, height**: Page dimensions in points (612 x 792)

```python
    # Page 1
    c.setFont("Helvetica-Bold", 16)
    c.drawString(1*inch, height - 1*inch, "Sample Business Report")
```
**What**: Add title to first page  
**setFont**: Helvetica-Bold at 16pt  
**drawString**: Place text at coordinates  
**(1 inch, height - 1 inch)**: 1 inch from left, 1 inch from top  
**Coordinate system**: (0,0) is bottom-left

```python
    c.setFont("Helvetica", 12)
    c.drawString(1*inch, height - 1.5*inch, "Q4 2024 Sales Summary")
```
**What**: Add subtitle  
**Font**: Regular Helvetica, 12pt  
**Position**: 0.5 inches below title

```python
    c.setFont("Helvetica", 10)
    y = height - 2*inch
```
**What**: Set font for body text and starting position  
**10pt**: Standard body text size  
**y**: Vertical position for content (2 inches from top)

```python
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
```
**What**: Content for page 1  
**Why**: Realistic business report data  
**Structure**: Title, metrics, regional data, product rankings  
**Numbers**: Specific values AI can extract and use for charts

```python
    for line in content:
        c.drawString(1*inch, y, line)
        y -= 0.25*inch
```
**What**: Draw each line of content  
**Loop**: Iterate through content list  
**y -= 0.25*inch**: Move down 1/4 inch for next line  
**Spacing**: 0.25 inch line height (readable spacing)

```python
    c.showPage()
```
**What**: Finish page 1 and start page 2  
**Why**: Create multi-page PDF  
**Effect**: Saves current page, starts new one

```python
    # Page 2
    c.setFont("Helvetica-Bold", 14)
    c.drawString(1*inch, height - 1*inch, "Future Outlook")
```
**What**: Title for page 2  
**Font**: Bold, 14pt (slightly smaller than page 1)  
**Position**: Same top position as page 1

```python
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
```
**What**: Content for page 2  
**Why**: Future outlook and strategic plans  
**Structure**: Projections and initiatives  
**Purpose**: Test multi-page PDF reading

```python
    for line in page2_content:
        c.drawString(1*inch, y, line)
        y -= 0.25*inch
```
**What**: Draw page 2 content  
**Same pattern**: Loop and position updates

```python
    c.save()
    print(f"✓ Created sample PDF: {filename}")
```
**What**: Save PDF to file  
**Why**: Finalize and write to disk  
**print**: Confirm creation succeeded

```python
if __name__ == "__main__":
    try:
        create_sample_pdf()
    except ImportError:
        print("⚠ reportlab not installed. Creating simple text-based PDF alternative...")
        print("Please install reportlab: pip install reportlab")
        print("Or place your own example.pdf in the project root directory")
```
**What**: Run when script executed directly  
**try/except**: Handle missing reportlab gracefully  
**ImportError**: Caught if reportlab not installed  
**Helpful message**: Tells user how to fix

---

## 🎯 Usage

### Generate PDF
```bash
python create_sample_pdf.py
```

### In Code
```python
from create_sample_pdf import create_sample_pdf

if not Path("example.pdf").exists():
    create_sample_pdf()
```

---

## 📊 PDF Structure

**Page 1: Business Metrics**
- Title and subtitle
- Key performance metrics (revenue, customers, satisfaction)
- Regional breakdown (North America, Europe, APAC)
- Top products ranking

**Page 2: Future Plans**
- Growth projections
- Strategic initiatives
- Expansion plans

---

## 🔍 Why This Data?

1. **Numeric values**: AI can extract for charts (75000, 45000, 30000)
2. **Categories**: Regional names work as chart labels
3. **Percentages**: Useful for pie charts
4. **Rankings**: Top products for bar charts
5. **Multi-page**: Tests page-range extraction

---

## 🚀 Example Workflows Using This PDF

### Read and Summarize
```
User: Read example.pdf and summarize it
AI: The Q4 2024 report shows $150K revenue with strong North American performance...
```

### Extract Data for Chart
```
User: Read example.pdf and create a bar chart of regional performance
AI: [Extracts NA: 75k, EU: 45k, APAC: 30k and creates chart]
```

### Complete Workflow
```
User: Read example.pdf, create dashboard, and email it
AI: [Reads PDF → Creates charts → Sends email with summary + attachment]
```

---

Simple but effective sample data generator!
