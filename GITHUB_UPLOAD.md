# GitHub Upload Instructions

## 📋 Pre-Upload Checklist

Before uploading to GitHub, ensure:
- ✅ `.env` file is in `.gitignore` (contains sensitive API keys)
- ✅ `__pycache__/` folders are excluded
- ✅ All dependencies are listed in `pyproject.toml`
- ✅ README.md is complete with documentation
- ✅ Code is tested and working

## 🚀 Step-by-Step Upload Process

### Step 1: Initialize Git Repository

```powershell
# Navigate to your project directory
cd "c:\Users\budis\source\repos\AI projects(ok & nok)\AI_Agent_MCP_Gemini"

# Initialize Git repository
git init

# Set your Git username and email (if not already set)
git config user.name "Your Name"
git config user.email "your.email@example.com"
```

### Step 2: Add Files to Git

```powershell
# Add all files (respecting .gitignore)
git add .

# Check what will be committed
git status

# Verify .env is NOT listed (should be ignored)
```

**Expected Output:**
```
Changes to be committed:
  new file:   .gitignore
  new file:   README.md
  new file:   USAGE.md
  new file:   GITHUB_UPLOAD.md
  new file:   agent.py
  new file:   mcp_server.py
  new file:   examples.py
  new file:   pyproject.toml
  ... (other files)
```

**⚠️ WARNING:** If you see `.env` in the list, **DO NOT COMMIT**. Run:
```powershell
git reset .env
```

### Step 3: Create Initial Commit

```powershell
git commit -m "Initial commit: AI Agent with MCP Tools and Gemini 2.0 Flash

- Implement 4 MCP tools: send_email, generate_chart, create_dashboard, read_pdf
- Integrate Gemini 2.0 Flash for natural language processing
- Add workflow orchestration with context passing
- Include auto-summarization and auto-attachment features
- Add comprehensive documentation and examples"
```

### Step 4: Connect to GitHub Repository

```powershell
# Add the remote repository
git remote add origin https://github.com/AI-Projects-list/AI-Agent-with-MCP-Tools-Gemini-2.0-Flash.git

# Verify remote was added
git remote -v
```

### Step 5: Push to GitHub

```powershell
# Create and push to main branch
git branch -M main
git push -u origin main
```

**If the repository already exists and you need to force push:**
```powershell
git push -u origin main --force
```

## 🔐 Security Best Practices

### Before Pushing, Verify:

1. **Check .env is not tracked:**
   ```powershell
   git ls-files | Select-String ".env"
   ```
   (Should return nothing)

2. **View what will be uploaded:**
   ```powershell
   git ls-files
   ```

3. **Remove sensitive files if accidentally added:**
   ```powershell
   git rm --cached .env
   git commit -m "Remove .env from tracking"
   ```

### Create .env.example Template

```powershell
# Create a template without real credentials
@"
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
"@ | Out-File -FilePath .env.example -Encoding utf8

# Add and commit the template
git add .env.example
git commit -m "Add .env.example template"
git push
```

## 📝 Post-Upload Tasks

After pushing to GitHub:

1. **Add Repository Description:**
   - Go to repository settings on GitHub
   - Add description: "AI Agent powered by Gemini 2.0 Flash with MCP tools for email, charts, dashboards, and PDF processing"

2. **Add Topics/Tags:**
   - `ai-agent`
   - `gemini-ai`
   - `mcp`
   - `model-context-protocol`
   - `python`
   - `email-automation`
   - `data-visualization`
   - `pdf-processing`

3. **Create Release (Optional):**
   ```powershell
   git tag -a v1.0.0 -m "Release v1.0.0: Initial stable release"
   git push origin v1.0.0
   ```

4. **Add GitHub Repository Badges to README:**
   Edit README.md and add at the top:
   ```markdown
   ![Python](https://img.shields.io/badge/python-3.11+-blue.svg)
   ![License](https://img.shields.io/badge/license-MIT-green.svg)
   ![Gemini](https://img.shields.io/badge/Gemini-2.0%20Flash-orange.svg)
   ```

## 🔄 Future Updates

To push updates to GitHub:

```powershell
# Make your changes, then:
git add .
git commit -m "Description of changes"
git push
```

## ❌ Common Issues & Solutions

### Issue: "Repository not found"
**Solution:** Verify repository URL and your GitHub permissions
```powershell
git remote set-url origin https://github.com/AI-Projects-list/AI-Agent-with-MCP-Tools-Gemini-2.0-Flash.git
```

### Issue: "Updates were rejected"
**Solution:** Pull latest changes first
```powershell
git pull origin main --rebase
git push
```

### Issue: "Authentication failed"
**Solution:** Use Personal Access Token instead of password
1. Generate token: https://github.com/settings/tokens
2. Use token as password when prompted

### Issue: "Large files"
**Solution:** Ensure output files are ignored
```powershell
# Add to .gitignore if not already there
echo "outputs/" >> .gitignore
git add .gitignore
git commit -m "Ignore output files"
```

## ✅ Verification

After upload, verify on GitHub:
- ✅ All code files are present
- ✅ README.md renders correctly with diagrams
- ✅ .env file is NOT visible
- ✅ Requirements are in pyproject.toml
- ✅ License file exists

## 📞 Need Help?

If you encounter issues:
1. Check GitHub's [Git documentation](https://docs.github.com/en/get-started/using-git)
2. Verify your Git installation: `git --version`
3. Check remote connection: `git remote -v`

---

**Repository URL:** https://github.com/AI-Projects-list/AI-Agent-with-MCP-Tools-Gemini-2.0-Flash
