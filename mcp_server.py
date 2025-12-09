"""
MCP Server with Email, Chart, and PDF Tools
"""
import asyncio
import json
import os
from pathlib import Path
from typing import Any, Dict, List
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import PyPDF2
import pdfplumber
from dotenv import load_dotenv
from mcp.server import Server
from mcp.types import Tool, TextContent

# Load environment variables
load_dotenv()

# Initialize MCP Server
app = Server("ai-agent-tools")

# Ensure output directories exist
CHARTS_DIR = Path(os.getenv("CHARTS_OUTPUT_DIR", "./outputs/charts"))
PDF_DIR = Path(os.getenv("PDF_OUTPUT_DIR", "./outputs/pdfs"))
CHARTS_DIR.mkdir(parents=True, exist_ok=True)
PDF_DIR.mkdir(parents=True, exist_ok=True)


@app.list_tools()
async def list_tools() -> List[Tool]:
    """List all available tools."""
    return [
        Tool(
            name="send_email",
            description="Send an email with optional attachments",
            inputSchema={
                "type": "object",
                "properties": {
                    "to": {"type": "string", "description": "Recipient email address"},
                    "subject": {"type": "string", "description": "Email subject"},
                    "body": {"type": "string", "description": "Email body content"},
                    "attachment_path": {
                        "type": "string",
                        "description": "Optional file path to attach",
                    },
                },
                "required": ["to", "subject", "body"],
            },
        ),
        Tool(
            name="generate_chart",
            description="Generate various types of charts (bar, line, pie, scatter) and save as image",
            inputSchema={
                "type": "object",
                "properties": {
                    "chart_type": {
                        "type": "string",
                        "enum": ["bar", "line", "pie", "scatter"],
                        "description": "Type of chart to generate",
                    },
                    "data": {
                        "type": "object",
                        "description": "Chart data as JSON object with labels and values",
                    },
                    "title": {"type": "string", "description": "Chart title"},
                    "filename": {
                        "type": "string",
                        "description": "Output filename (without extension)",
                    },
                },
                "required": ["chart_type", "data", "title", "filename"],
            },
        ),
        Tool(
            name="read_pdf",
            description="Extract text content from a PDF file",
            inputSchema={
                "type": "object",
                "properties": {
                    "pdf_path": {"type": "string", "description": "Path to PDF file"},
                    "pages": {
                        "type": "string",
                        "description": "Page numbers to extract (e.g., '1-3' or 'all')",
                        "default": "all",
                    },
                },
                "required": ["pdf_path"],
            },
        ),
        Tool(
            name="create_dashboard",
            description="Create a multi-chart dashboard with multiple visualizations",
            inputSchema={
                "type": "object",
                "properties": {
                    "charts": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "chart_type": {"type": "string"},
                                "data": {"type": "object"},
                                "title": {"type": "string"},
                            },
                        },
                        "description": "Array of chart configurations",
                    },
                    "dashboard_title": {
                        "type": "string",
                        "description": "Overall dashboard title",
                    },
                    "filename": {"type": "string", "description": "Output filename"},
                },
                "required": ["charts", "dashboard_title", "filename"],
            },
        ),
    ]


@app.call_tool()
async def call_tool(name: str, arguments: Any) -> List[TextContent]:
    """Handle tool calls."""
    
    if name == "send_email":
        return await send_email_tool(arguments)
    elif name == "generate_chart":
        return await generate_chart_tool(arguments)
    elif name == "read_pdf":
        return await read_pdf_tool(arguments)
    elif name == "create_dashboard":
        return await create_dashboard_tool(arguments)
    else:
        raise ValueError(f"Unknown tool: {name}")


async def send_email_tool(args: Dict[str, Any]) -> List[TextContent]:
    """Send email using SMTP."""
    try:
        smtp_host = os.getenv("SMTP_HOST", "smtp.gmail.com")
        smtp_port = int(os.getenv("SMTP_PORT", "587"))
        email_address = os.getenv("SMTP_USER") or os.getenv("EMAIL_FROM")
        email_password = os.getenv("SMTP_PASSWORD")
        
        if not email_address or not email_password:
            return [TextContent(
                type="text",
                text="Error: Email credentials not configured in .env file"
            )]
        
        # Create message
        msg = MIMEMultipart()
        msg["From"] = email_address
        msg["To"] = args["to"]
        msg["Subject"] = args["subject"]
        
        # Add body
        msg.attach(MIMEText(args["body"], "plain"))
        
        # Add attachment if provided
        if "attachment_path" in args and args["attachment_path"]:
            attachment_path = Path(args["attachment_path"])
            if attachment_path.exists():
                with open(attachment_path, "rb") as f:
                    # Detect file type from extension
                    file_ext = attachment_path.suffix.lower()
                    if file_ext == ".pdf":
                        subtype = "pdf"
                    elif file_ext in [".png", ".jpg", ".jpeg", ".gif"]:
                        subtype = "octet-stream"
                    else:
                        subtype = "octet-stream"
                    
                    attach = MIMEApplication(f.read(), _subtype=subtype)
                    attach.add_header(
                        "Content-Disposition",
                        "attachment",
                        filename=attachment_path.name,
                    )
                    msg.attach(attach)
            else:
                return [TextContent(
                    type="text",
                    text=f"Error: Attachment file not found: {attachment_path}"
                )]
        
        # Send email
        with smtplib.SMTP(smtp_host, smtp_port) as server:
            server.starttls()
            server.login(email_address, email_password)
            server.send_message(msg)
        
        return [TextContent(
            type="text",
            text=f"Email sent successfully to {args['to']}"
        )]
        
    except Exception as e:
        return [TextContent(type="text", text=f"Error sending email: {str(e)}")]


async def generate_chart_tool(args: Dict[str, Any]) -> List[TextContent]:
    """Generate a chart and save it."""
    try:
        chart_type = args["chart_type"]
        data = args["data"]
        title = args["title"]
        filename = args["filename"]
        
        # Set style
        sns.set_style("whitegrid")
        plt.figure(figsize=(10, 6))
        
        if chart_type == "bar":
            plt.bar(data["labels"], data["values"])
            plt.xlabel(data.get("xlabel", "Categories"))
            plt.ylabel(data.get("ylabel", "Values"))
            
        elif chart_type == "line":
            plt.plot(data["labels"], data["values"], marker="o")
            plt.xlabel(data.get("xlabel", "X-axis"))
            plt.ylabel(data.get("ylabel", "Y-axis"))
            
        elif chart_type == "pie":
            plt.pie(data["values"], labels=data["labels"], autopct="%1.1f%%")
            
        elif chart_type == "scatter":
            plt.scatter(data["x"], data["y"])
            plt.xlabel(data.get("xlabel", "X-axis"))
            plt.ylabel(data.get("ylabel", "Y-axis"))
        
        plt.title(title)
        plt.tight_layout()
        
        # Save chart
        output_path = CHARTS_DIR / f"{filename}.png"
        plt.savefig(output_path, dpi=300, bbox_inches="tight")
        plt.close()
        
        return [TextContent(
            type="text",
            text=f"Chart generated successfully: {output_path}"
        )]
        
    except Exception as e:
        return [TextContent(type="text", text=f"Error generating chart: {str(e)}")]


async def read_pdf_tool(args: Dict[str, Any]) -> List[TextContent]:
    """Extract text from PDF."""
    try:
        pdf_path = Path(args["pdf_path"])
        if not pdf_path.exists():
            return [TextContent(type="text", text=f"Error: PDF file not found: {pdf_path}")]
        
        pages_spec = args.get("pages", "all")
        text_content = []
        
        with pdfplumber.open(pdf_path) as pdf:
            total_pages = len(pdf.pages)
            
            if pages_spec == "all":
                pages_to_extract = range(total_pages)
            else:
                # Parse page range like "1-3"
                if "-" in pages_spec:
                    start, end = pages_spec.split("-")
                    pages_to_extract = range(int(start) - 1, int(end))
                else:
                    pages_to_extract = [int(pages_spec) - 1]
            
            for page_num in pages_to_extract:
                if 0 <= page_num < total_pages:
                    page = pdf.pages[page_num]
                    text = page.extract_text()
                    text_content.append(f"--- Page {page_num + 1} ---\n{text}\n")
        
        full_text = "\n".join(text_content)
        
        return [TextContent(
            type="text",
            text=f"PDF Content Extracted ({len(text_content)} pages):\n\n{full_text}"
        )]
        
    except Exception as e:
        return [TextContent(type="text", text=f"Error reading PDF: {str(e)}")]


async def create_dashboard_tool(args: Dict[str, Any]) -> List[TextContent]:
    """Create a dashboard with multiple charts."""
    try:
        charts = args["charts"]
        dashboard_title = args["dashboard_title"]
        filename = args["filename"]
        
        num_charts = len(charts)
        cols = 2
        rows = (num_charts + 1) // 2
        
        fig, axes = plt.subplots(rows, cols, figsize=(15, 5 * rows))
        fig.suptitle(dashboard_title, fontsize=16, fontweight="bold")
        
        if num_charts == 1:
            axes = [axes]
        else:
            axes = axes.flatten()
        
        for idx, chart_config in enumerate(charts):
            ax = axes[idx]
            chart_type = chart_config["chart_type"]
            data = chart_config["data"]
            title = chart_config["title"]
            
            if chart_type == "bar":
                ax.bar(data["labels"], data["values"])
            elif chart_type == "line":
                ax.plot(data["labels"], data["values"], marker="o")
            elif chart_type == "pie":
                ax.pie(data["values"], labels=data["labels"], autopct="%1.1f%%")
            elif chart_type == "scatter":
                ax.scatter(data["x"], data["y"])
            
            ax.set_title(title)
        
        # Hide unused subplots
        for idx in range(num_charts, len(axes)):
            axes[idx].axis("off")
        
        plt.tight_layout()
        
        # Save dashboard
        output_path = CHARTS_DIR / f"{filename}.png"
        plt.savefig(output_path, dpi=300, bbox_inches="tight")
        plt.close()
        
        return [TextContent(
            type="text",
            text=f"Dashboard created successfully: {output_path}"
        )]
        
    except Exception as e:
        return [TextContent(type="text", text=f"Error creating dashboard: {str(e)}")]


async def main():
    """Run the MCP server."""
    from mcp.server.stdio import stdio_server
    
    async with stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options(),
        )


if __name__ == "__main__":
    asyncio.run(main())
