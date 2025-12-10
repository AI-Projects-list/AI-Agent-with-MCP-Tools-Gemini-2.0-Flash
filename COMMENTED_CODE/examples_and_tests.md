# examples.py & Test Files - Documentation

## 📋 examples.py Overview

**Purpose**: Demonstrate all AI Agent capabilities with working examples.

**What it does**:
- Shows 6 different usage patterns
- Tests all 4 tools (email, chart, PDF, dashboard)
- Demonstrates single and multi-tool workflows
- Interactive menu for trying examples

**Benefits**:
- ✅ Learn by example
- ✅ Copy-paste ready code
- ✅ Progressive complexity (simple → advanced)
- ✅ Validates agent works correctly

---

## 🎯 Six Examples Explained

### 1. Chart Generation (Simple)
```python
task = """Create a bar chart showing monthly sales data:
    - January: 15000
    - February: 18000
    ...
    Title it 'Monthly Sales 2024' and save as 'sales_chart'"""
```
**What**: Single tool (generate_chart)  
**Why**: Test basic chart creation  
**Pattern**: Natural language → AI parses → Creates chart  
**Output**: `outputs/charts/sales_chart.png`

### 2. Dashboard Creation (Moderate)
```python
task = """Create a dashboard with:
    1. A pie chart showing market share...
    2. A line chart showing quarterly revenue...
    Title the dashboard 'Business Overview 2024'"""
```
**What**: Single tool (create_dashboard) with multiple charts  
**Why**: Test multi-chart layouts  
**Pattern**: AI parses 2 chart configs from one request  
**Output**: `outputs/charts/business_dashboard.png`

### 3. PDF Reading (Simple)
```python
task = "Read the PDF file located at 'example.pdf' and summarize its contents"
```
**What**: Single tool (read_pdf)  
**Why**: Test PDF text extraction  
**Smart**: Auto-creates example.pdf if missing  
**Output**: Text summary in console

### 4. Email Sending (Simple)
```python
task = """Send an email to bd.setiawan.tech@gmail.com with:
    - Subject: Weekly Report
    - Body: Here is the weekly sales report..."""
```
**What**: Single tool (send_email)  
**Why**: Test SMTP functionality  
**Note**: Requires valid SMTP credentials  
**Output**: Email sent

### 5. Complex Workflow (Sequential)
```python
# Step 1: Generate chart
result1 = agent.process_query("Create a bar chart...")

# Step 2: Generate dashboard  
result2 = agent.process_query("Create a dashboard...")

# Step 3: Email chart
result3 = agent.process_query("Send email... and attach...")
```
**What**: Three separate AI calls  
**Why**: Show step-by-step control  
**Pattern**: Manual workflow orchestration  
**Use case**: When you need intermediate results

### 6. Complete Workflow (Automated)
```python
task = """Read example.pdf, create a dashboard with:
    - A bar chart showing Regional Performance: 
      North America (75000), Europe (45000), Asia Pacific (30000)
    Then send it to bd.setiawan.tech@gmail.com with subject...
    and attach the dashboard"""
```
**What**: Multi-tool workflow in ONE request  
**Why**: Test AI's workflow orchestration  
**Magic**: AI figures out steps, context passing, auto-attachment  
**Steps AI creates**:
1. read_pdf → extracts content
2. create_dashboard → creates visualization
3. send_email → auto-attaches dashboard, auto-summarizes PDF

**This is the power of the system**: One natural language request → Complete automation!

---

## 🔧 Key Code Patterns

### Safe PDF Creation
```python
pdf_path = Path("example.pdf")
if not pdf_path.exists():
    print("Creating sample PDF file...")
    from create_sample_pdf import create_sample_pdf
    create_sample_pdf()
```
**What**: Ensure PDF exists before reading  
**Why**: Prevent file not found errors  
**Pattern**: Defensive programming

### Agent Lifecycle
```python
agent = AIAgent()
try:
    result = await agent.execute_task(task)
finally:
    await agent.cleanup()
```
**What**: Create, use, cleanup agent  
**Why**: Proper resource management  
**finally**: Cleanup even if error occurs

---

## 📊 test_workflow.py & test_complete.py

### test_workflow.py
**Purpose**: Test specific workflow scenarios  
**Focus**: Dashboard creation and email workflows  
**Use**: Regression testing after changes

### test_complete.py
**Purpose**: End-to-end integration test  
**What**: Tests the complete "read PDF → create dashboard → email" workflow  
**Validation**: Ensures all systems work together  
**Use**: Before deployment or after major changes

**Example Test**:
```python
task = """Read example.pdf, create a bar chart dashboard with 
regional sales data, and email to bd.setiawan.tech@gmail.com"""
```
**Validates**:
- ✓ PDF reading works
- ✓ AI extracts data correctly
- ✓ Dashboard generation works
- ✓ Context passing works
- ✓ Auto-attachment works
- ✓ Auto-summary works
- ✓ Email sending works

---

## 🚀 How to Use

### Interactive Menu
```bash
python examples.py
```
Choose 1-6 to run specific example.

### Run Specific Example
```python
# In your code
from examples import example_chart_generation
await example_chart_generation()
```

### Run Tests
```bash
python test_complete.py
python test_workflow.py
```

---

## 📈 Progression Path

**Start Here** → **Then Try** → **Finally Master**
1. Chart Gen → Dashboard → Complex Workflow
2. PDF Read → Email → Complete Workflow
3. Single Tools → Multi-Tools → Full Automation

---

Learn the system through examples!
