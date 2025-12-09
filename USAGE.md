# AI Agent with MCP Tools - Usage Examples

## Quick Start

Run the agent interactively:
```bash
python agent.py
```

## Example Commands

### ✅ Working Examples (Specific Data)

1. **Create Chart + Email**
```
Create a bar chart showing monthly sales (Jan: 15000, Feb: 18000, Mar: 22000), title it 'Q1 Sales', save as 'q1_sales', and email it to bd.setiawan.tech@gmail.com
```

2. **Read PDF + Create Dashboard + Email**
```
Read example.pdf, create a bar chart showing regional sales (North America: 75000, Europe: 45000, Asia Pacific: 30000), save as 'regional_sales', and email it with PDF summary to bd.setiawan.tech@gmail.com
```

3. **PDF Summary Email Only**
```
Read example.pdf and send a summary to bd.setiawan.tech@gmail.com
```

### ❌ Avoid Vague Requests

Don't say:
- "create dashboard and send it" (too vague - what data?)
- "make a chart from the PDF" (AI can't infer what metrics to chart)

### 📧 Email Tips

The system automatically:
- Generates PDF summaries for email body
- Attaches charts/dashboards created in the same workflow
- Uses your SMTP credentials from `.env`

## Running Tests

### Individual Test
```bash
python test_complete.py
```

### All Examples
```bash
python examples.py
```
Choose from 6 different workflow examples.

## Environment Setup

Ensure your `.env` file has:
```env
GEMINI_API_KEY=your_key_here
SMTP_USER=your_email@gmail.com
SMTP_PASSWORD=your_app_password
```

## Troubleshooting

**Dashboard creation fails:**
- Make sure you specify actual data values in your request
- Use specific metrics like "North America: 75000, Europe: 45000"

**No email attachment:**
- Charts/dashboards must be created BEFORE the send_email step
- Check the workflow debug output for `[Context] ✓ Saved chart path`

**Email not sending:**
- Verify SMTP credentials in `.env`
- Use Gmail App Password, not regular password
- Enable 2FA and generate app password at: https://myaccount.google.com/apppasswords
