# AI Agent with MCP Tools + Gemini 2.0 Flash

An end-to-end AI Agent that uses Google's Gemini 2.0 Flash model with Model Context Protocol (MCP) tools for sending emails, generating charts/dashboards, and reading PDF files.

## 🎯 Overview

This project demonstrates a sophisticated AI agent that can:
- **Understand natural language** requests using Gemini 2.0 Flash
- **Execute multi-step workflows** combining multiple tools
- **Handle complex tasks** like reading PDFs, creating visualizations, and sending emails
- **Pass context** between tools for intelligent automation

## 🏗️ Architecture Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER INPUT                              │
│  "Read PDF, create dashboard, and email it to manager@co.com"  │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                    GEMINI 2.0 FLASH AI                          │
│  • Analyzes user request                                        │
│  • Identifies required tools                                    │
│  • Structures workflow with multiple steps                      │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                    WORKFLOW ORCHESTRATOR                         │
│  Executes tools in sequence:                                    │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │ Step 1:      │  │ Step 2:      │  │ Step 3:      │         │
│  │ read_pdf     │→ │ create_chart │→ │ send_email   │         │
│  └──────────────┘  └──────────────┘  └──────────────┘         │
│                                                                  │
│  • Context passing between steps                                │
│  • Auto-summarization of PDF content                            │
│  • Auto-attachment of generated charts                          │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                      MCP TOOL LAYER                             │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐  ┌──────────┐ │
│  │ read_pdf   │  │ generate   │  │ create     │  │ send     │ │
│  │            │  │ _chart     │  │ _dashboard │  │ _email   │ │
│  │ • Extract  │  │ • Bar      │  │ • Multi    │  │ • SMTP   │ │
│  │   text     │  │ • Line     │  │   chart    │  │ • Attach │ │
│  │ • Pages    │  │ • Pie      │  │ • Custom   │  │ • Send   │ │
│  │           │  │ • Scatter  │  │   layouts  │  │          │ │
│  └────────────┘  └────────────┘  └────────────┘  └──────────┘ │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                         OUTPUT                                   │
│  • Charts saved to outputs/charts/                              │
│  • Email sent with summary + attachment                         │
│  • Conversational response to user                              │
└─────────────────────────────────────────────────────────────────┘
```

## 📊 Detailed Workflow Diagram

```mermaid
graph TD
    A[User Request] --> B{Gemini AI Parser}
    B --> C{Single Tool?}
    C -->|Yes| D[Direct Tool Execution]
    C -->|No| E[Multi-Tool Workflow]
    
    E --> F[Step 1: Read PDF]
    F --> G[Context: PDF Content Stored]
    G --> H[Step 2: Generate Chart]
    H --> I[Context: Chart Path Stored]
    I --> J[Step 3: Prepare Email]
    
    J --> K{Has PDF Content?}
    K -->|Yes| L[Generate Summary with Gemini]
    L --> M[Set Email Body]
    
    J --> N{Has Chart Path?}
    N -->|Yes| O[Add Attachment Path]
    
    M --> P[Send Email via SMTP]
    O --> P
    P --> Q[Return Success Response]
    
    D --> R[Single Tool Result]
    R --> S[Generate Response]
    Q --> S
    S --> T[Display to User]
    
    style B fill:#ff9800
    style E fill:#4caf50
    style L fill:#2196f3
    style P fill:#f44336
```

## 🔄 How It Works - Step by Step

### 1. **User Input Processing**
```python
# User types a natural language request
"Read example.pdf, create a dashboard, and email it"
```

### 2. **AI Analysis (Gemini 2.0 Flash)**
```json
{
  "action": "use_tools",
  "workflow": [
    {"tool": "read_pdf", "arguments": {...}},
    {"tool": "create_dashboard", "arguments": {...}},
    {"tool": "send_email", "arguments": {...}}
  ]
}
```

### 3. **Context-Aware Execution**
- **Step 1**: Read PDF → Store content in `context_data['pdf_content']`
- **Step 2**: Create chart → Store path in `context_data['chart_path']`
- **Step 3**: Send email:
  - Auto-generate summary from `pdf_content`
  - Auto-attach file from `chart_path`

### 4. **Smart Features**
- ✅ **Auto-summarization**: PDF content automatically summarized by Gemini
- ✅ **Auto-attachment**: Charts automatically attached to emails
- ✅ **Context passing**: Data flows seamlessly between tools
- ✅ **Error handling**: Graceful failure with informative messages

## ✨ Features

- **📧 Email Tool**: Send emails with attachments using SMTP (Gmail supported)
- **📊 Chart Generation**: Create bar, line, pie, and scatter charts with Matplotlib
- **📈 Dashboard Creation**: Generate multi-chart dashboards with custom layouts
- **📄 PDF Reading**: Extract text from PDF files with page selection support
- **🤖 Gemini 2.0 Flash**: Powered by Google's latest and fastest AI model
- **🔧 MCP Integration**: Tools exposed via Model Context Protocol
- **🔄 Workflow Orchestration**: Execute multi-step tasks with context passing
- **🎯 Smart Automation**: Auto-summarization and auto-attachment capabilities

## 🎬 Demo Examples

### Example 1: Simple Chart Creation
```
You: Create a bar chart showing Q1 sales: Jan (15000), Feb (18000), Mar (22000)
Agent: ✓ Chart created at outputs/charts/q1_sales.png
```

### Example 2: Complete Workflow
```
You: Read example.pdf, create a regional sales chart (NA: 75k, EU: 45k, APAC: 30k), 
     and email it with summary to manager@company.com

Agent: 
  ✓ PDF read (794 chars extracted)
  ✓ Chart created: outputs/charts/regional_sales.png
  ✓ Email sent with PDF summary and chart attachment
```

### Example 3: PDF Analysis
```
You: Read example.pdf and send a summary to team@company.com
Agent: ✓ Email sent with AI-generated summary
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.11+
- Poetry (for dependency management)
- Gmail account with App Password enabled
- Google AI API key (Gemini)

### Step 1: Clone the Repository
```bash
git clone https://github.com/AI-Projects-list/AI-Agent-with-MCP-Tools-Gemini-2.0-Flash.git
cd AI-Agent-with-MCP-Tools-Gemini-2.0-Flash
```

### Step 2: Install Dependencies

```bash
# Using Poetry (recommended)
poetry install

# Or using pip
pip install google-generativeai mcp python-dotenv aiosmtplib email-validator matplotlib seaborn pandas pypdf2 pdfplumber pillow anyio
```

### Step 3: Configure Environment Variables

Create a `.env` file in the project root:

```env
# Gemini API Configuration (get from https://aistudio.google.com/apikey)
GEMINI_API_KEY=your_gemini_api_key_here

# Gmail SMTP Configuration
SMTP_USER=your_email@gmail.com
SMTP_PASSWORD=your_gmail_app_password

# SMTP Server Settings
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587

# File Paths
PDF_PATH=example.pdf
CHART_OUTPUT_DIR=outputs/charts
```

**Important**: 
- For Gmail, generate an [App Password](https://support.google.com/accounts/answer/185833) (don't use your regular password)
- Get your Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey)

### Step 4: Create Sample PDF (Optional)
```bash
poetry run python create_sample_pdf.py
```

### Step 5: Verify Setup
```bash
poetry run python setup_check.py
```

This verifies:
- ✓ All dependencies installed
- ✓ Environment variables configured
- ✓ Output directories created
- ✓ Gemini API connection works
- ✓ SMTP credentials valid

## 💻 Usage

### Interactive Mode
```bash
poetry run python examples.py
```

Then type your requests in natural language:
```
> Create a bar chart showing Q1 sales: Jan (15000), Feb (18000), Mar (22000)
> Read example.pdf and summarize it
> Create a dashboard with sales data and email it to team@company.com
```

### Programmatic Usage
```python
from agent import AIAgent

# Initialize the agent
agent = AIAgent()

# Single tool request
result = agent.process_query(
    "Create a line chart showing temperature trends: Mon (72), Tue (75), Wed (71), Thu (78)"
)

# Multi-tool workflow
result = agent.process_query(
    "Read example.pdf, create a chart with key metrics, and email summary to manager@company.com"
)
```

### Example Workflows

See `USAGE.md` for detailed examples and `examples.py` for working code samples.

## 🛠️ Available Tools

### 1. 📧 send_email
Send emails with optional attachments (PDF, PNG, images).

**Parameters:**
- `to`: Recipient email address
- `subject`: Email subject line
- `body`: Email body content
- `attachment_path`: Optional file path to attach

**Example:**
```
Send email to team@company.com with subject "Monthly Report" and attach sales_chart.png
```

### 2. 📊 generate_chart
Create bar, line, pie, or scatter charts.

**Parameters:**
- `chart_type`: bar | line | pie | scatter
- `data`: Chart data with labels and values
- `title`: Chart title
- `filename`: Output filename (saved to outputs/charts/)

**Data format:**
```json
{
    "labels": ["Product A", "Product B", "Product C"],
    "values": [45000, 32000, 28000],
    "xlabel": "Products",
    "ylabel": "Revenue ($)"
}
```

### 3. 📈 create_dashboard
Generate multi-chart dashboards with custom layouts.

**Parameters:**
- `charts`: Array of chart configurations
- `dashboard_title`: Overall dashboard title
- `filename`: Output filename

**Example:**
```python
{
    "charts": [
        {"type": "bar", "data": {...}, "title": "Sales by Region"},
        {"type": "line", "data": {...}, "title": "Trend Over Time"}
    ],
    "dashboard_title": "Q4 Performance Dashboard"
}
```

### 4. 📄 read_pdf
Extract text from PDF files with page selection.

**Parameters:**
- `pdf_path`: Path to PDF file
- `pages`: Page range (e.g., "1-3", "all", "1,3,5")

**Example:**
```
Read example.pdf pages 1-5
```

## 📁 Project Structure

```
AI_Agent_MCP_Gemini/
├── .env                      # Environment variables (API keys, SMTP config)
├── .gitignore               # Git ignore patterns
├── pyproject.toml           # Poetry dependencies
├── README.md                # This file
├── USAGE.md                 # Detailed usage guide
├── agent.py                 # AI Agent with Gemini integration
├── mcp_server.py            # MCP server with 4 tools
├── examples.py              # Interactive examples
├── setup_check.py           # Environment verification
├── create_sample_pdf.py     # Sample PDF generator
├── test_workflow.py         # Workflow tests
├── test_complete.py         # End-to-end test
├── utils.py                 # Utility functions
└── outputs/
    ├── charts/              # Generated charts and dashboards
    └── pdfs/                # PDF output directory
```

## 🧪 Testing

### Run Complete Workflow Test
```bash
poetry run python test_complete.py
```

This will:
1. ✓ Read `example.pdf`
2. ✓ Create a regional sales dashboard
3. ✓ Email the dashboard with PDF summary

### Run Individual Examples
```bash
poetry run python examples.py
```

Choose from 6 example workflows:
1. Chart generation
2. Dashboard creation
3. PDF reading
4. Email sending
5. Complex workflow
6. Complete end-to-end workflow

## 🔧 Troubleshooting

### Common Issues

**"GEMINI_API_KEY not found"**
- Ensure `.env` file exists in project root
- Check API key is valid at https://aistudio.google.com/apikey

**"SMTP authentication failed"**
- Use Gmail App Password, not your regular password
- Enable 2FA on Google account first
- Verify `SMTP_USER` and `SMTP_PASSWORD` in `.env`

**"Module not found"**
- Run `poetry install` to install all dependencies
- Activate virtual environment: `poetry shell`

**"Chart not created"**
- Provide specific data values in your request
- Example: "Create bar chart: Jan (100), Feb (150), Mar (200)"

**"Dashboard has no charts"**
- Ensure you specify chart data, not just titles
- Each chart needs labels, values, and type

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- **Google Gemini 2.0 Flash** - Fast and powerful AI model
- **Model Context Protocol (MCP)** - Tool integration framework
- **Anthropic** - MCP specification and reference implementation

## 📞 Support

For questions or issues:
- Open an issue on GitHub
- Check `USAGE.md` for detailed examples
- Review `examples.py` for working code

---

**Made with ❤️ using Gemini 2.0 Flash and MCP**

# Generate chart
await agent.process_query(
    "Create a bar chart of Q1 sales: Jan (15k), Feb (18k), Mar (22k). Save as 'q1_sales'"
)

# Send email with chart
await agent.process_query(
    "Send an email to manager@company.com with subject 'Q1 Report' "
    "and attach the file outputs/charts/q1_sales.png"
)
```

### Analyze PDF and Create Summary Dashboard

```python
# Read PDF
result = await agent.process_query("Read example.pdf and extract key metrics")

# Create dashboard based on PDF data
await agent.process_query(
    "Create a dashboard with the metrics from the PDF"
)
```

## Troubleshooting

**Import Error: No module named 'mcp'**
```bash
pip install mcp
```

**Email sending fails:**
- Ensure you're using an App Password, not your regular Gmail password
- Check that 2FA is enabled on your Google account
- Verify SMTP settings in `.env`

**Gemini API errors:**
- Verify your API key is correct in `.env`
- Check you have API quota available
- Ensure you're using the correct model name: `gemini-2.0-flash`

## License

MIT License

## Contributing

Feel free to submit issues and pull requests!
