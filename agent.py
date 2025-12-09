"""
AI Agent using Gemini 2.0 Flash with MCP Tools
"""
import asyncio
import json
import os
import subprocess
from typing import List, Dict, Any
from pathlib import Path
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))


class AIAgent:
    """AI Agent with MCP tool integration."""
    
    def __init__(self, model_name: str = "gemini-2.0-flash"):
        self.model_name = model_name
        self.model = genai.GenerativeModel(model_name)
        self.tools: List[Dict[str, Any]] = []
        self.conversation_history: List[Dict[str, str]] = []
        self._load_tools()
        
    def _load_tools(self):
        """Load available tools configuration."""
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
            {
                "name": "read_pdf",
                "description": "Extract text content from a PDF file",
                "parameters": {
                    "pdf_path": "string - Path to PDF file",
                    "pages": "string (optional) - Page numbers (e.g., '1-3' or 'all')"
                }
            },
            {
                "name": "create_dashboard",
                "description": "Create a multi-chart dashboard",
                "parameters": {
                    "charts": "array - Array of chart configurations",
                    "dashboard_title": "string - Overall dashboard title",
                    "filename": "string - Output filename"
                }
            }
        ]
        
    async def call_tool(self, tool_name: str, arguments: Dict[str, Any]) -> str:
        """Call a tool by importing and executing the MCP server functions."""
        try:
            # Import MCP server functions
            import sys
            sys.path.insert(0, str(Path(__file__).parent))
            import mcp_server
            
            if tool_name == "send_email":
                result = await mcp_server.send_email_tool(arguments)
            elif tool_name == "generate_chart":
                result = await mcp_server.generate_chart_tool(arguments)
            elif tool_name == "read_pdf":
                result = await mcp_server.read_pdf_tool(arguments)
            elif tool_name == "create_dashboard":
                result = await mcp_server.create_dashboard_tool(arguments)
            else:
                return f"Error: Unknown tool '{tool_name}'"
            
            # Extract text from result
            if result and len(result) > 0:
                return result[0].text
            return "Tool executed successfully"
            
        except Exception as e:
            return f"Error executing tool: {str(e)}"
    
    def get_tools_description(self) -> str:
        """Get a formatted description of available tools."""
        tools_desc = "Available Tools:\n\n"
        for tool in self.tools:
            tools_desc += f"- {tool['name']}: {tool['description']}\n"
            tools_desc += f"  Parameters: {json.dumps(tool['parameters'], indent=2)}\n\n"
        return tools_desc
    
    async def process_query(self, user_query: str) -> str:
        """Process a user query using Gemini and MCP tools."""
        
        # Build context with tools information
        system_prompt = f"""You are an AI assistant with access to the following tools:

{self.get_tools_description()}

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

IMPORTANT: 
- When sending email after creating a chart/dashboard, the system will automatically attach the created file. You don't need to specify attachment_path.
- When summarizing PDF content for email, the system will automatically generate a summary. Just set body to a placeholder like "Summary will be generated".
- Charts and dashboards are automatically saved to outputs/charts/ directory.
- For complex workflows like "read PDF, create dashboard, send email", structure it as separate steps:
  Step 1: read_pdf to get the data
  Step 2: Use generate_chart (for single chart) OR create_dashboard (for multiple charts) with SPECIFIC data. You MUST provide actual data values, not empty arrays.
  Step 3: send_email (attachment and summary will be auto-populated from previous steps)
- If user asks to "create dashboard and send", "read PDF and email", or similar combinations, ALWAYS use workflow (use_tools) with multiple steps, NOT single tool calls.
- When creating a dashboard from PDF data, extract specific metrics (like regional sales: North America 75000, Europe 45000, Asia Pacific 30000) and create charts with that data. Never create empty charts arrays.
    ]
}}

If the task doesn't require a tool, just respond normally with:
{{
    "action": "respond",
    "message": "your response"
}}

Be helpful and conversational. When you use tools, explain what you're doing.
"""
        
        # Add to conversation history
        self.conversation_history.append({"role": "user", "content": user_query})
        
        # Create the full prompt
        full_prompt = f"{system_prompt}\n\nUser Query: {user_query}\n\nYour response (in JSON format):"
        
        # Generate response
        response = self.model.generate_content(full_prompt)
        response_text = response.text.strip()
        
        print(f"\n[Agent Response]: {response_text}\n")
        
        # Try to parse as JSON
        try:
            # Clean up response if it has markdown code blocks
            if "```json" in response_text:
                response_text = response_text.split("```json")[1].split("```")[0].strip()
            elif "```" in response_text:
                response_text = response_text.split("```")[1].split("```")[0].strip()
            
            response_data = json.loads(response_text)
            
            if response_data.get("action") == "use_tool":
                # Single tool execution
                tool_name = response_data["tool"]
                arguments = response_data["arguments"]
                
                print(f"[Agent] Using tool: {tool_name} with arguments: {arguments}")
                
                # Call the tool
                tool_result = await self.call_tool(tool_name, arguments)
                
                # Generate a final response incorporating the tool result
                final_prompt = f"""The tool '{tool_name}' was executed with result:

{tool_result}

Please provide a conversational response to the user explaining what was done and the result."""
                
                final_response = self.model.generate_content(final_prompt)
                final_message = final_response.text
                
                self.conversation_history.append({"role": "assistant", "content": final_message})
                return final_message
            
            elif response_data.get("action") == "use_tools":
                # Multi-tool workflow execution
                workflow = response_data["workflow"]
                workflow_results = []
                context_data = {}
                
                print(f"\n[Agent] Executing workflow with {len(workflow)} steps...\n")
                
                for idx, step in enumerate(workflow, 1):
                    tool_name = step["tool"]
                    arguments = step["arguments"]
                    description = step.get("description", "")
                    
                    print(f"Step {idx}: {description}")
                    print(f"  Tool: {tool_name}")
                    
                    # Show current context for debugging
                    if context_data:
                        print(f"  [Context Available]: {list(context_data.keys())}")
                    
                    # For email tool, dynamically update body and attachment using AI
                    if tool_name == "send_email":
                        # Generate proper email body and attachment from context
                        email_body_parts = []
                        
                        if "pdf_content" in context_data:
                            # Summarize PDF content
                            summary_prompt = f"""Summarize the following PDF content in 3-5 sentences:

{context_data['pdf_content'][:2000]}

Provide a concise, professional summary."""
                            
                            summary_response = self.model.generate_content(summary_prompt)
                            summary = summary_response.text.strip()
                            email_body_parts.append(summary)
                            print(f"  [Updated] Email body with PDF summary")
                        
                        # If user provided a body, use it; otherwise use generated summary
                        if not arguments.get("body") or "will be generated" in arguments.get("body", "").lower():
                            if email_body_parts:
                                arguments["body"] = "\n\n".join(email_body_parts)
                            else:
                                arguments["body"] = "Please see the attached dashboard."
                        
                        # Add chart attachment if available
                        if "chart_path" in context_data:
                            arguments["attachment_path"] = context_data["chart_path"]
                            print(f"  [Updated] Email attachment: {context_data['chart_path']}")
                        elif not arguments.get("attachment_path"):
                            # No attachment specified and none in context
                            print(f"  [Warning] No attachment available in context")
                    
                    print(f"  Arguments: {arguments}")
                    
                    # Call the tool
                    tool_result = await self.call_tool(tool_name, arguments)
                    workflow_results.append({
                        "step": idx,
                        "tool": tool_name,
                        "description": description,
                        "result": tool_result
                    })
                    
                    # Store result for potential use in next steps
                    if tool_name == "read_pdf":
                        context_data["pdf_content"] = tool_result
                        print(f"  [Context] Saved PDF content ({len(tool_result)} chars)")
                    elif tool_name in ["generate_chart", "create_dashboard"]:
                        # Extract file path from result
                        print(f"  [Debug] Looking for chart path in result...")
                        if "outputs" in tool_result or "chart" in tool_result.lower():
                            import re
                            # Try multiple patterns to match the file path
                            patterns = [
                                r'outputs[\\\/]charts[\\\/][\w_-]+\.png',
                                r'outputs\\charts\\[\w_-]+\.png',
                                r'outputs/charts/[\w_-]+\.png',
                            ]
                            
                            file_path = None
                            for pattern in patterns:
                                match = re.search(pattern, tool_result)
                                if match:
                                    file_path = match.group(0)
                                    break
                            
                            if file_path:
                                # Normalize path separators
                                file_path = file_path.replace('\\', '/')
                                context_data["chart_path"] = file_path
                                print(f"  [Context] ✓ Saved chart path: {file_path}")
                            else:
                                print(f"  [Context] ✗ Could not extract chart path from: {tool_result[:100]}")
                    
                    print(f"  Result: {tool_result[:100]}...\n")
                
                # Generate final summary
                workflow_summary = "\n".join([
                    f"Step {r['step']} ({r['tool']}): {r['description']}\n  Result: {r['result']}"
                    for r in workflow_results
                ])
                
                final_prompt = f"""A multi-step workflow was executed with the following results:

{workflow_summary}

Please provide a conversational summary to the user explaining what was accomplished across all steps."""
                
                final_response = self.model.generate_content(final_prompt)
                final_message = final_response.text
                
                self.conversation_history.append({"role": "assistant", "content": final_message})
                return final_message
                
            else:
                message = response_data.get("message", response_text)
                self.conversation_history.append({"role": "assistant", "content": message})
                return message
                
        except json.JSONDecodeError:
            # If not valid JSON, treat as regular response
            self.conversation_history.append({"role": "assistant", "content": response_text})
            return response_text
    
    async def chat(self):
        """Start an interactive chat session."""
        print("\n=== AI Agent with MCP Tools ===")
        print("Model: gemini-2.0-flash")
        print(f"Available tools: {[t['name'] for t in self.tools]}")
        print("Type 'quit' or 'exit' to end the session.\n")
        
        while True:
            try:
                user_input = input("\nYou: ").strip()
                
                if user_input.lower() in ["quit", "exit"]:
                    print("Goodbye!")
                    break
                
                if not user_input:
                    continue
                
                response = await self.process_query(user_input)
                print(f"\nAgent: {response}")
                
            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
            except Exception as e:
                print(f"\nError: {str(e)}")
    
    async def execute_task(self, task: str) -> str:
        """Execute a single task and return the result."""
        result = await self.process_query(task)
        return result
    
    async def cleanup(self):
        """Cleanup resources."""
        pass


async def main():
    """Main entry point."""
    agent = AIAgent(model_name="gemini-2.0-flash")
    
    try:
        await agent.chat()
    finally:
        await agent.cleanup()


if __name__ == "__main__":
    asyncio.run(main())
