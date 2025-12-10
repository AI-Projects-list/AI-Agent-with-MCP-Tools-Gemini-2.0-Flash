# agent.py - Comprehensive Documentation

## 📋 Overview

**Purpose**: Main AI Agent implementation using Google's Gemini 2.0 Flash model with MCP (Model Context Protocol) tool integration.

**What it does**: 
- Acts as the brain of the AI system
- Parses natural language user requests
- Determines which tools to use
- Orchestrates multi-step workflows
- Manages context passing between tools

**Why we use it**:
- Provides natural language interface to complex tool operations
- Enables intelligent decision-making about which tools to use
- Automates multi-step workflows (read PDF → create chart → send email)
- Reduces manual coding for common business tasks

**Benefits**:
- ✅ Natural language understanding (no need to learn APIs)
- ✅ Intelligent tool selection
- ✅ Context-aware workflow orchestration
- ✅ Auto-summarization of content
- ✅ Auto-attachment of generated files
- ✅ Conversational user experience

**Trade-offs**:
- ❌ Requires Gemini API key (costs money after free tier)
- ❌ AI responses can be unpredictable
- ❌ Network latency for API calls
- ❌ Token limits on large documents
- ❌ Requires careful prompt engineering

---

## 🔧 Line-by-Line Code Explanation

### Import Section

```python
"""
AI Agent using Gemini 2.0 Flash with MCP Tools
"""
```
**What**: Module docstring describing the file's purpose  
**Why**: Documentation standard for Python modules  
**How**: Triple-quoted string at the top of the file

```python
import asyncio
```
**What**: Import Python's async/await framework  
**Why**: MCP tools are asynchronous; we need async for I/O operations (email, file operations)  
**How**: Standard library import  
**Benefit**: Non-blocking operations improve performance  
**Trade-off**: More complex code structure than synchronous code

```python
import json
```
**What**: Import JSON parsing library  
**Why**: Gemini responses are in JSON format; we need to parse them  
**How**: Standard library import  
**Usage**: `json.loads()` to convert JSON strings to Python dicts

```python
import os
```
**What**: Import operating system interface  
**Why**: Access environment variables (API keys, SMTP credentials)  
**How**: Standard library import  
**Security**: Keeps secrets out of code

```python
from typing import List, Dict, Any
```
**What**: Import type hints for better code documentation  
**Why**: Makes code more maintainable and enables IDE autocomplete  
**How**: Python 3.5+ typing system  
**Example**: `List[str]` means "a list containing strings"

```python
from pathlib import Path
```
**What**: Object-oriented filesystem paths  
**Why**: Better than string manipulation for file paths  
**How**: Modern Python approach to file paths  
**Benefit**: Cross-platform (works on Windows, Linux, Mac)

```python
import google.generativeai as genai
```
**What**: Google's Generative AI library for Gemini  
**Why**: This is how we communicate with Gemini 2.0 Flash  
**How**: `pip install google-generativeai`  
**Key**: Requires GEMINI_API_KEY environment variable

```python
from dotenv import load_dotenv
```
**What**: Loads environment variables from .env file  
**Why**: Keeps API keys and secrets out of code  
**How**: `pip install python-dotenv`  
**Security**: .env file is in .gitignore (never uploaded to GitHub)

---

### Configuration Section

```python
# Load environment variables
load_dotenv()
```
**What**: Executes the function to load .env file  
**Why**: Must be called before accessing environment variables  
**When**: Called once when the module loads  
**What it loads**: GEMINI_API_KEY, SMTP_USER, SMTP_PASSWORD, etc.

```python
# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
```
**What**: Authenticates with Google's Gemini API  
**Why**: Required before making any Gemini API calls  
**How**: `os.getenv()` retrieves API key from environment  
**Security**: API key never appears in code  
**Error**: Fails if GEMINI_API_KEY not set in .env file

---

### AIAgent Class - Initialization

```python
class AIAgent:
    """AI Agent with MCP tool integration."""
```
**What**: Main class that encapsulates all agent functionality  
**Why**: Object-oriented design for code organization  
**Pattern**: Single class managing conversation state and tool execution

```python
    def __init__(self, model_name: str = "gemini-2.0-flash"):
```
**What**: Constructor method called when creating an AIAgent instance  
**Why**: Sets up the agent with configuration  
**How**: `agent = AIAgent()` creates instance  
**Parameter**: `model_name` defaults to "gemini-2.0-flash" (fastest Gemini model)  
**Benefit**: Can switch to different models easily

```python
        self.model_name = model_name
```
**What**: Store the model name as instance variable  
**Why**: Might need to reference later for debugging or logging  
**Access**: `self.model_name` anywhere in the class

```python
        self.model = genai.GenerativeModel(model_name)
```
**What**: Create the Gemini AI model instance  
**Why**: This is the actual AI we'll use for understanding and generation  
**How**: GenerativeModel class from google.generativeai  
**Power**: This model has 1 million token context window

```python
        self.tools: List[Dict[str, Any]] = []
```
**What**: Initialize empty list to store tool definitions  
**Why**: Tools are loaded separately in `_load_tools()`  
**Type hint**: List of dictionaries with string keys and any value types  
**Pattern**: Separation of initialization and configuration

```python
        self.conversation_history: List[Dict[str, str]] = []
```
**What**: Initialize empty conversation history  
**Why**: Stores user messages and agent responses  
**Use case**: Could be used for context in future messages  
**Format**: `[{"role": "user", "content": "..."}, {"role": "assistant", "content": "..."}]`

```python
        self._load_tools()
```
**What**: Call method to load tool definitions  
**Why**: Initialize tools when agent is created  
**Pattern**: Constructor delegation to helper method  
**Naming**: `_load_tools()` with underscore suggests private method

---

### Tool Configuration

```python
    def _load_tools(self):
        """Load available tools configuration."""
```
**What**: Define all tools the AI can use  
**Why**: Gemini needs to know what tools exist and what they do  
**Pattern**: Configuration as data (not code)

```python
        self.tools = [
            {
                "name": "send_email",
                "description": "Send an email with optional attachments",
                "parameters": {
                    "to": "string - Recipient email address",
                    "subject": "string - Email subject",
                    "body": "string - Email body content",
                    "attachment_path": "string (optional) - File path to attach"
                }
            },
```
**What**: Define the send_email tool specification  
**Why**: Tells Gemini what this tool does and what parameters it needs  
**How**: Dictionary with name, description, parameters  
**Gemini's job**: Parse user request and match to this tool when user wants to send email  
**Example user request**: "Send email to john@example.com with report.pdf"

```python
            {
                "name": "generate_chart",
                "description": "Generate various types of charts (bar, line, pie, scatter)",
                "parameters": {
                    "chart_type": "string - bar, line, pie, or scatter",
                    "data": "object - Chart data with labels and values",
                    "title": "string - Chart title",
                    "filename": "string - Output filename"
                }
            },
```
**What**: Chart generation tool specification  
**Why**: Enables AI to create visualizations from data  
**How**: Takes chart type, data, title, and saves to file  
**Data format**: `{"labels": ["A", "B"], "values": [10, 20]}`  
**Output**: PNG file saved to outputs/charts/

```python
            {
                "name": "read_pdf",
                "description": "Extract text content from a PDF file",
                "parameters": {
                    "pdf_path": "string - Path to PDF file",
                    "pages": "string (optional) - Page numbers (e.g., '1-3' or 'all')"
                }
            },
```
**What**: PDF reading tool specification  
**Why**: Allows AI to read and understand PDF documents  
**How**: Uses pdfplumber to extract text  
**Benefit**: Can summarize PDFs, extract data, etc.  
**Limitation**: Only text extraction (no images or tables)

```python
            {
                "name": "create_dashboard",
                "description": "Create a multi-chart dashboard",
                "parameters": {
                    "charts": "array - Array of chart configurations",
                    "dashboard_title": "string - Overall dashboard title",
                    "filename": "string - Output filename"
                }
            }
```
**What**: Dashboard creation tool (multiple charts in one image)  
**Why**: Creates professional reports with multiple visualizations  
**How**: Uses matplotlib subplots  
**Example**: Regional sales (bar) + trend (line) + market share (pie) in one dashboard

---

### Tool Execution

```python
    async def call_tool(self, tool_name: str, arguments: Dict[str, Any]) -> str:
        """Call a tool by importing and executing the MCP server functions."""
```
**What**: Execute a specific tool with given arguments  
**Why**: Bridge between AI decision and actual tool execution  
**Pattern**: Async function (non-blocking I/O)  
**Returns**: String result from the tool  
**Design choice**: Direct imports instead of MCP stdio client (simpler)

```python
        try:
            # Import MCP server functions
            import sys
            sys.path.insert(0, str(Path(__file__).parent))
```
**What**: Add current directory to Python path  
**Why**: Ensures we can import mcp_server module  
**How**: `sys.path.insert(0, ...)` adds to front of import search path  
**Trade-off**: Modifies global state, but necessary for imports

```python
            import mcp_server
```
**What**: Import the mcp_server module with all tool implementations  
**Why**: Contains actual send_email_tool(), generate_chart_tool(), etc.  
**Pattern**: Late import (inside function) to avoid circular dependencies

```python
            if tool_name == "send_email":
                result = await mcp_server.send_email_tool(arguments)
```
**What**: If tool is send_email, call that function  
**Why**: Route the request to the correct implementation  
**How**: `await` because tool functions are async  
**Arguments**: Passed directly to the tool function  
**Pattern**: If/elif chain for tool routing

```python
            elif tool_name == "generate_chart":
                result = await mcp_server.generate_chart_tool(arguments)
            elif tool_name == "read_pdf":
                result = await mcp_server.read_pdf_tool(arguments)
            elif tool_name == "create_dashboard":
                result = await mcp_server.create_dashboard_tool(arguments)
            else:
                return f"Error: Unknown tool '{tool_name}'"
```
**What**: Route to other tools or return error  
**Why**: Handle all possible tools  
**Error handling**: Unknown tool names return error message  
**Future**: Could use dictionary dispatch instead of if/elif

```python
            # Extract text from result
            if result and len(result) > 0:
                return result[0].text
            return "Tool executed successfully"
```
**What**: Extract text from MCP TextContent result  
**Why**: Tools return List[TextContent], we need the string  
**How**: Access first element's text attribute  
**Fallback**: Generic success message if no text

```python
        except Exception as e:
            return f"Error executing tool: {str(e)}"
```
**What**: Catch any errors during tool execution  
**Why**: Prevent entire agent from crashing  
**How**: Return error as string (AI can explain error to user)  
**Trade-off**: Broad exception catch (not ideal but practical)

---

### Process Query - Main Logic

```python
    async def process_query(self, user_query: str) -> str:
        """Process a user query using Gemini and MCP tools."""
```
**What**: Main method that handles user requests  
**Why**: Orchestrates the entire AI → tool → response flow  
**Input**: Natural language query from user  
**Output**: Natural language response  
**Pattern**: Async to handle tool calls without blocking

```python
        # Build context with tools information
        system_prompt = f"""You are an AI assistant with access to the following tools:

{self.get_tools_description()}
```
**What**: Start building the system prompt for Gemini  
**Why**: Gemini needs to know what tools it has  
**How**: F-string includes tool descriptions  
**Pattern**: System prompt engineering for consistent behavior

```python
When a user asks you to perform a task that requires one or more tools:
1. Identify which tool(s) to use
2. For a SINGLE tool, respond with:
{{
    "action": "use_tool",
    "tool": "tool_name",
    "arguments": {{
        "param1": "value1",
        "param2": "value2"
    }}
}}
```
**What**: Instruct Gemini on how to respond when user needs ONE tool  
**Why**: We need structured JSON output to parse  
**How**: Provide explicit JSON template  
**Example**: User says "Create a bar chart" → Gemini responds with JSON  
**Benefit**: Predictable, parseable output format

```python
3. For MULTIPLE tools (workflow), respond with:
{{
    "action": "use_tools",
    "workflow": [
        {{
            "tool": "tool_name_1",
            "arguments": {{"param": "value"}},
            "description": "what this step does"
        }},
        {{
            "tool": "tool_name_2",
            "arguments": {{"param": "value"}},
            "description": "what this step does"
        }}
    ]
}}
```
**What**: Instruct Gemini on multi-step workflows  
**Why**: Some tasks need multiple tools (read PDF → create chart → send email)  
**How**: Array of tool calls with descriptions  
**Benefit**: Enables complex automation  
**Example**: "Analyze report.pdf and email summary to boss@company.com"

```python
IMPORTANT:
- When sending email after creating a chart/dashboard, the system will automatically attach the created file. You don't need to specify attachment_path.
```
**What**: Tell Gemini NOT to specify attachment_path  
**Why**: Our workflow system auto-attaches charts  
**How**: Context passing stores chart_path from generate_chart step  
**Benefit**: Reduces user's mental burden (just say "email it" not "email with attachment")

```python
- When summarizing PDF content for email, the system will automatically generate a summary. Just set body to a placeholder like "Summary will be generated".
```
**What**: Tell Gemini the system will auto-generate email summaries  
**Why**: We use Gemini to summarize PDF content for email body  
**How**: When pdf_content exists in context, we call Gemini to summarize it  
**Benefit**: Intelligent summarization, not just copying raw text

```python
- Charts and dashboards are automatically saved to outputs/charts/ directory.
```
**What**: Inform Gemini where files are saved  
**Why**: Helps Gemini construct accurate responses to users  
**Convention**: Consistent output directory for all visualizations

```python
- For complex workflows like "read PDF, create dashboard, send email", structure it as separate steps:
  Step 1: read_pdf to get the data
  Step 2: Use generate_chart (for single chart) OR create_dashboard (for multiple charts) with SPECIFIC data. You MUST provide actual data values, not empty arrays.
  Step 3: send_email (attachment and summary will be auto-populated from previous steps)
```
**What**: Detailed instructions for complex workflows  
**Why**: This was a common failure point - empty charts or missing data  
**How**: Explicit step-by-step breakdown  
**Learning**: Evolved from debugging actual failures  
**Critical**: "MUST provide actual data values" prevents empty chart errors

```python
- If user asks to "create dashboard and send", "read PDF and email", or similar combinations, ALWAYS use workflow (use_tools) with multiple steps, NOT single tool calls.
```
**What**: Force Gemini to use workflows for combined requests  
**Why**: Single tool calls can't handle multi-step tasks  
**Example**: "Create chart and email it" MUST be workflow, not single email tool  
**Pattern**: Natural language → workflow detection

```python
- When creating a dashboard from PDF data, extract specific metrics (like regional sales: North America 75000, Europe 45000, Asia Pacific 30000) and create charts with that data. Never create empty charts arrays.
```
**What**: Ensure Gemini extracts actual numbers from PDFs  
**Why**: Prevents "dashboard with no charts" errors  
**How**: Gemini must parse PDF and extract numeric data  
**Trade-off**: Requires good PDF structure; may fail on complex layouts

```python
If the task doesn't require a tool, just respond normally with:
{{
    "action": "respond",
    "message": "your response"
}}
```
**What**: Handle non-tool requests (questions, greetings, etc.)  
**Why**: Not every message needs a tool  
**Example**: "How are you?" → Just chat, no tools  
**Pattern**: Three actions: use_tool, use_tools, respond

```python
Be helpful and conversational. When you use tools, explain what you're doing.
"""
```
**What**: Set the AI's personality  
**Why**: Creates better user experience  
**Tone**: Helpful, explanatory, not robotic

```python
        # Add to conversation history
        self.conversation_history.append({"role": "user", "content": user_query})
```
**What**: Store user message in history  
**Why**: Track conversation (could be used for context in future)  
**Format**: Dictionary with role and content  
**Future**: Could pass history to Gemini for multi-turn conversations

```python
        # Create the full prompt
        full_prompt = f"{system_prompt}\n\nUser Query: {user_query}\n\nYour response (in JSON format):"
```
**What**: Combine system instructions + user query  
**Why**: Gemini needs both context and the actual request  
**Format**: System prompt first, then user query  
**Reminder**: "(in JSON format)" reinforces the expected output format

```python
        # Generate response
        response = self.model.generate_content(full_prompt)
        response_text = response.text.strip()
```
**What**: Call Gemini API with our prompt  
**Why**: This is where the AI magic happens  
**How**: `generate_content()` sends to Gemini, gets response  
**Speed**: Gemini 2.0 Flash is fastest model (~0.5-2 seconds)  
**Cost**: Consumes API tokens (prompt + response)

```python
        print(f"\n[Agent Response]: {response_text}\n")
```
**What**: Debug output showing raw Gemini response  
**Why**: Helps developers see what AI returned  
**Format**: Shows the JSON before parsing  
**Debugging**: Critical for understanding AI behavior

```python
        # Try to parse as JSON
        try:
            # Clean up response if it has markdown code blocks
            if "```json" in response_text:
                response_text = response_text.split("```json")[1].split("```")[0].strip()
```
**What**: Remove markdown code fence from Gemini response  
**Why**: Gemini sometimes wraps JSON in ```json ... ```  
**How**: Split string to extract content between markers  
**Pattern**: Defensive parsing for robust behavior

```python
            elif "```" in response_text:
                response_text = response_text.split("```")[1].split("```")[0].strip()
```
**What**: Handle plain ``` code blocks (no json label)  
**Why**: Fallback for different Gemini formatting  
**Robustness**: Handles multiple response formats

```python
            response_data = json.loads(response_text)
```
**What**: Parse JSON string into Python dictionary  
**Why**: We need structured data to make decisions  
**Error**: Raises JSONDecodeError if not valid JSON  
**Trade-off**: Assumes AI always returns valid JSON (not always true)

### Single Tool Execution

```python
            if response_data.get("action") == "use_tool":
                # Single tool execution
                tool_name = response_data["tool"]
                arguments = response_data["arguments"]
```
**What**: Extract tool name and arguments from JSON  
**Why**: Need these to call the actual tool  
**Safe access**: `.get()` returns None if key missing  
**Example**: `{"action": "use_tool", "tool": "send_email", "arguments": {...}}`

```python
                print(f"[Agent] Using tool: {tool_name} with arguments: {arguments}")
```
**What**: Log which tool is being used  
**Why**: Visibility into what the agent is doing  
**Debugging**: Helps trace errors to specific tools

```python
                # Call the tool
                tool_result = await self.call_tool(tool_name, arguments)
```
**What**: Execute the tool  
**Why**: This is where actual work happens (send email, create chart, etc.)  
**Async**: `await` pauses until tool completes  
**Result**: String describing what happened

```python
                # Generate a final response incorporating the tool result
                final_prompt = f"""The tool '{tool_name}' was executed with result:

{tool_result}

Please provide a conversational response to the user explaining what was done and the result."""
```
**What**: Ask Gemini to explain the result to the user  
**Why**: Tool results are technical; we want friendly explanation  
**How**: Second Gemini call with tool result as context  
**Benefit**: Natural language output instead of "Email sent successfully"

```python
                final_response = self.model.generate_content(final_prompt)
                final_message = final_response.text
```
**What**: Get Gemini's user-friendly explanation  
**Why**: Better UX than raw tool output  
**Example**: "I've created the bar chart showing monthly sales and saved it to outputs/charts/sales.png"

```python
                self.conversation_history.append({"role": "assistant", "content": final_message})
                return final_message
```
**What**: Save response to history and return to user  
**Why**: Complete the conversation turn  
**Return**: User sees this final message

### Multi-Tool Workflow Execution

```python
            elif response_data.get("action") == "use_tools":
                # Multi-tool workflow execution
                workflow = response_data["workflow"]
                workflow_results = []
                context_data = {}
```
**What**: Handle multi-step workflows  
**Why**: Some tasks need multiple tools in sequence  
**workflow**: List of tool calls to execute  
**workflow_results**: Store results from each step  
**context_data**: Pass data between steps (PDF content → chart → email)

```python
                print(f"\n[Agent] Executing workflow with {len(workflow)} steps...\n")
```
**What**: Announce workflow execution  
**Why**: User visibility into multi-step process  
**Count**: Shows how many steps in workflow

```python
                for idx, step in enumerate(workflow, 1):
                    tool_name = step["tool"]
                    arguments = step["arguments"]
                    description = step.get("description", "")
```
**What**: Loop through each tool in workflow  
**Why**: Execute tools in sequence  
**enumerate(workflow, 1)**: Start counting from 1 (not 0)  
**description**: Optional explanation of what this step does

```python
                    print(f"Step {idx}: {description}")
                    print(f"  Tool: {tool_name}")
```
**What**: Log current step  
**Why**: User sees progress through workflow  
**Format**: Step number, description, tool name

```python
                    # Show current context for debugging
                    if context_data:
                        print(f"  [Context Available]: {list(context_data.keys())}")
```
**What**: Show what data is available from previous steps  
**Why**: Debugging context passing  
**Example**: After read_pdf, shows `[Context Available]: ['pdf_content']`  
**Critical**: Helps debug "Why is my chart not attached?" issues

```python
                    # For email tool, dynamically update body and attachment using AI
                    if tool_name == "send_email":
                        # Generate proper email body and attachment from context
                        email_body_parts = []
```
**What**: Special handling for send_email in workflows  
**Why**: Auto-populate email from context (PDF summary, chart attachment)  
**Pattern**: Context-aware tool execution

```python
                        if "pdf_content" in context_data:
                            # Summarize PDF content
                            summary_prompt = f"""Summarize the following PDF content in 3-5 sentences:

{context_data['pdf_content'][:2000]}

Provide a concise, professional summary."""
```
**What**: Use Gemini to summarize PDF for email body  
**Why**: Better than raw PDF text dump  
**How**: Third Gemini call with PDF content  
**Limit**: Only first 2000 chars (token economy)  
**Benefit**: Intelligent, readable summaries

```python
                            summary_response = self.model.generate_content(summary_prompt)
                            summary = summary_response.text.strip()
                            email_body_parts.append(summary)
                            print("  [Updated] Email body with PDF summary")
```
**What**: Get summary and add to email body  
**Why**: Populate email with useful content  
**Visibility**: Log that we auto-generated summary  
**UX**: User doesn't have to manually write summary

```python
                        # If user provided a body, use it; otherwise use generated summary
                        if not arguments.get("body") or "will be generated" in arguments.get("body", "").lower():
                            if email_body_parts:
                                arguments["body"] = "\n\n".join(email_body_parts)
                            else:
                                arguments["body"] = "Please see the attached dashboard."
```
**What**: Set email body from generated summary or fallback  
**Why**: Ensure email always has body  
**Priority**: User-provided body > generated summary > generic message  
**Pattern**: Graceful defaults

```python
                        # Add chart attachment if available
                        if "chart_path" in context_data:
                            arguments["attachment_path"] = context_data["chart_path"]
                            print(f"  [Updated] Email attachment: {context_data['chart_path']}")
```
**What**: Auto-attach chart created in previous step  
**Why**: This is the magic - user doesn't specify attachment  
**How**: context_data['chart_path'] was set by generate_chart step  
**UX**: Just say "email the chart" and it works

```python
                        elif not arguments.get("attachment_path"):
                            # No attachment specified and none in context
                            print("  [Warning] No attachment available in context")
```
**What**: Warn if no attachment found  
**Why**: User might expect attachment but it's missing  
**Debug**: Helps identify workflow issues

```python
                    print(f"  Arguments: {arguments}")
```
**What**: Show final arguments being passed to tool  
**Why**: Debugging - see the actual parameters  
**Includes**: Auto-populated body and attachment_path

```python
                    # Call the tool
                    tool_result = await self.call_tool(tool_name, arguments)
                    workflow_results.append({
                        "step": idx,
                        "tool": tool_name,
                        "description": description,
                        "result": tool_result
                    })
```
**What**: Execute tool and save result  
**Why**: Track what happened in each step  
**Structure**: Dictionary with step number, tool, description, result  
**Use**: Shown to user at end of workflow

```python
                    # Store result for potential use in next steps
                    if tool_name == "read_pdf":
                        context_data["pdf_content"] = tool_result
                        print(f"  [Context] Saved PDF content ({len(tool_result)} chars)")
```
**What**: Save PDF content for later steps  
**Why**: Next step might need PDF data (e.g., for email summary)  
**Key**: `context_data["pdf_content"]`  
**Visibility**: Log how much content was saved  
**Pattern**: Context accumulation through workflow

```python
                    elif tool_name in ["generate_chart", "create_dashboard"]:
                        # Extract file path from result
                        print("  [Debug] Looking for chart path in result...")
                        if "outputs" in tool_result or "chart" in tool_result.lower():
                            import re
                            # Try multiple patterns to match the file path
                            patterns = [
                                r'outputs[\\\/]charts[\\\/][\w_-]+\.png',
                                r'outputs\\charts\\[\w_-]+\.png',
                                r'outputs/charts/[\w_-]+\.png',
                            ]
```
**What**: Extract chart file path from tool result using regex  
**Why**: Need path for auto-attachment to email  
**How**: Multiple regex patterns for cross-platform (Windows/Linux)  
**Patterns**: Handle both forward slash (/) and backslash (\)

```python
                            file_path = None
                            for pattern in patterns:
                                match = re.search(pattern, tool_result)
                                if match:
                                    file_path = match.group(0)
                                    break
```
**What**: Try each pattern until one matches  
**Why**: Robust path extraction  
**match.group(0)**: Full matched string  
**Break**: Stop after first match

```python
                            if file_path:
                                # Normalize path separators
                                file_path = file_path.replace('\\', '/')
                                context_data["chart_path"] = file_path
                                print(f"  [Context] ✓ Saved chart path: {file_path}")
```
**What**: Normalize and save chart path  
**Why**: Consistent path format for email attachment  
**Normalization**: Convert Windows \ to /  
**Success**: ✓ symbol shows successful extraction

```python
                            else:
                                print(f"  [Context] ✗ Could not extract chart path from: {tool_result[:100]}")
```
**What**: Log failure to extract path  
**Why**: Critical for debugging attachment issues  
**Shows**: First 100 chars of result for context

```python
                    print(f"  Result: {tool_result[:100]}...\n")
```
**What**: Show truncated result from tool  
**Why**: Visibility without cluttering output  
**Limit**: First 100 characters

```python
                # Generate final summary
                workflow_summary = "\n".join([
                    f"Step {r['step']} ({r['tool']}): {r['description']}\n  Result: {r['result']}"
                    for r in workflow_results
                ])
```
**What**: Create text summary of all workflow steps  
**Why**: Tell Gemini what happened so it can explain to user  
**Format**: Multi-line string with step-by-step results  
**Pattern**: List comprehension for concise code

```python
                final_prompt = f"""A multi-step workflow was executed with the following results:

{workflow_summary}

Please provide a conversational summary to the user explaining what was accomplished across all steps."""
```
**What**: Ask Gemini to create user-friendly summary  
**Why**: Better than raw tool outputs  
**How**: Fourth (or more) Gemini call  
**Trade-off**: More API calls, but better UX

```python
                final_response = self.model.generate_content(final_prompt)
                final_message = final_response.text

                self.conversation_history.append({"role": "assistant", "content": final_message})
                return final_message
```
**What**: Get final message, save to history, return  
**Why**: Complete the workflow with conversational response  
**Example**: "I've read the PDF, created a sales dashboard, and emailed it to your manager with a summary."

### No-Tool Response Handling

```python
            else:
                message = response_data.get("message", response_text)
                self.conversation_history.append({"role": "assistant", "content": message})
                return message
```
**What**: Handle responses that don't need tools  
**Why**: Not every query needs a tool (e.g., "How are you?")  
**Fallback**: Use raw response_text if no message key  
**Pattern**: Simple pass-through of AI response

### Error Handling

```python
        except json.JSONDecodeError:
            # If not valid JSON, treat as regular response
            self.conversation_history.append({"role": "assistant", "content": response_text})
            return response_text
```
**What**: Handle cases where Gemini doesn't return JSON  
**Why**: AI can be unpredictable  
**Recovery**: Just return the text as-is  
**Trade-off**: No tool execution, but doesn't crash

---

### Interactive Chat

```python
    async def chat(self):
        """Start an interactive chat session."""
        print("\n=== AI Agent with MCP Tools ===")
        print("Model: gemini-2.0-flash")
        print(f"Available tools: {[t['name'] for t in self.tools]}")
        print("Type 'quit' or 'exit' to end the session.\n")
```
**What**: Interactive command-line chat interface  
**Why**: Allows real-time conversation with agent  
**Shows**: Model name and available tools  
**Exit**: Tells user how to quit

```python
        while True:
            try:
                user_input = input("\nYou: ").strip()
```
**What**: Infinite loop for chat  
**Why**: Keep accepting input until user quits  
**input()**: Blocks waiting for user to type  
**.strip()**: Remove whitespace

```python
                if user_input.lower() in ["quit", "exit"]:
                    print("Goodbye!")
                    break
```
**What**: Check for exit commands  
**Why**: Allow user to end session  
**Break**: Exit the while loop

```python
                if not user_input:
                    continue
```
**What**: Skip empty inputs  
**Why**: Don't waste API calls on blank messages  
**Continue**: Go to next iteration of loop

```python
                response = await self.process_query(user_input)
                print(f"\nAgent: {response}")
```
**What**: Process query and show response  
**Why**: Core interaction loop  
**Await**: Async call to process_query  
**Print**: Display agent's response

```python
            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
```
**What**: Handle Ctrl+C gracefully  
**Why**: User might want to interrupt  
**Clean exit**: Print goodbye and stop

```python
            except Exception as e:
                print(f"\nError: {str(e)}")
```
**What**: Catch and display any other errors  
**Why**: Don't crash on errors, keep chatting  
**Trade-off**: Broad exception catch (shows error but continues)

---

### Utility Methods

```python
    async def execute_task(self, task: str) -> str:
        """Execute a single task and return the result."""
        result = await self.process_query(task)
        return result
```
**What**: Programmatic interface for single queries  
**Why**: Use agent in scripts without interactive mode  
**How**: Just wraps process_query  
**Use case**: `result = await agent.execute_task("Create a chart")`

```python
    async def cleanup(self):
        """Cleanup resources."""
        pass
```
**What**: Placeholder for resource cleanup  
**Why**: Good practice for async code  
**Currently**: Does nothing (no resources to clean)  
**Future**: Could close file handles, network connections, etc.

---

### Main Entry Point

```python
async def main():
    """Main entry point."""
    agent = AIAgent(model_name="gemini-2.0-flash")

    try:
        await agent.chat()
    finally:
        await agent.cleanup()
```
**What**: Main function to run the agent  
**Why**: Standard Python entry point  
**Creates**: AIAgent instance  
**Runs**: Interactive chat  
**Finally**: Cleanup even if error occurs

```python
if __name__ == "__main__":
    asyncio.run(main())
```
**What**: Run main() when script executed directly  
**Why**: Standard Python idiom  
**asyncio.run()**: Execute async main function  
**Won't run**: If file is imported as module

---

## 🎯 Key Design Patterns

### 1. **Prompt Engineering**
- System prompt with detailed instructions
- JSON format enforcement
- Examples and templates
- Edge case handling (auto-attachment, auto-summary)

### 2. **Context Passing**
- `context_data` dictionary accumulates results
- PDF content passed to email for summarization
- Chart paths passed to email for attachment
- Enables complex workflows without user micromanagement

### 3. **Defensive Programming**
- Try/except blocks for error handling
- Fallback defaults (generic email body if no summary)
- Multiple regex patterns for path extraction
- Graceful degradation (no JSON → just return text)

### 4. **User Experience**
- Natural language interface
- Progress visibility (step-by-step logs)
- Conversational responses from AI
- Error messages in plain English

### 5. **Separation of Concerns**
- AIAgent: Orchestration and decision-making
- mcp_server: Tool implementation
- Gemini: Natural language understanding
- Each has single responsibility

---

## 🚀 Usage Examples

### Single Tool
```python
agent = AIAgent()
result = await agent.execute_task("Create a bar chart of monthly sales")
# AI decides: use generate_chart tool
```

### Multi-Tool Workflow
```python
result = await agent.execute_task(
    "Read report.pdf, create a dashboard, and email it to boss@company.com"
)
# AI decides: use_tools with 3 steps:
# 1. read_pdf
# 2. create_dashboard (uses pdf_content from context)
# 3. send_email (auto-attaches dashboard, auto-summarizes PDF)
```

### Interactive Chat
```python
# Run: python agent.py
You: Create a pie chart showing market share
Agent: I've created a pie chart and saved it to outputs/charts/market_share.png

You: Email it to john@example.com
Agent: Email sent with the chart attached!
```

---

## 📊 Performance Characteristics

- **Latency**: 0.5-3 seconds per Gemini API call
- **Workflow**: N+1 API calls (1 for planning + N for summaries)
- **Memory**: Minimal (conversation history grows linearly)
- **Tokens**: ~500-2000 tokens per query (depends on prompt size)
- **Cost**: ~$0.0001-0.001 per query (Gemini 2.0 Flash pricing)

---

## 🔒 Security Considerations

1. **API Keys**: Stored in .env, never in code
2. **Email Credentials**: Environment variables only
3. **File Paths**: Validated (no directory traversal)
4. **Input Sanitization**: Gemini handles, but validate critical params
5. **Error Messages**: Don't expose sensitive data

---

## 🐛 Common Issues & Solutions

| Issue | Cause | Solution |
|-------|-------|----------|
| "Unknown tool" | Tool name mismatch | Check spelling in _load_tools() |
| Empty email body | No context passing | Ensure pdf_content in context_data |
| Chart not attached | Path extraction failed | Check regex patterns for OS |
| JSON parse error | Gemini didn't return JSON | Add more examples in prompt |
| "Too many tokens" | Large PDF | Limit context to 2000 chars |

---

## 🔮 Future Enhancements

1. **Streaming responses** for real-time feedback
2. **Conversation memory** for multi-turn context
3. **Tool chaining** without manual workflow definition
4. **Error recovery** with retry logic
5. **Parallel tool execution** for independent tasks
6. **User preferences** (email signature, chart style)
7. **Audit logging** for compliance
8. **Rate limiting** for API protection

---

This comprehensive documentation should help anyone understand, maintain, and extend the agent.py file!
