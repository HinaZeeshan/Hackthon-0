# 🤖 AI Employee - Bronze Tier Setup Guide

> **Your Personal AI Employee - Local-first, Agent-driven, Human-in-the-loop**

This guide will help you set up and run the Bronze Tier of the Personal AI Employee hackathon project.

---

## 📋 Bronze Tier Deliverables

- ✅ Obsidian vault with Dashboard.md and Company_Handbook.md
- ✅ One working Watcher script (File System monitoring)
- ✅ Claude Code successfully reading from and writing to the vault
- ✅ Basic folder structure: /Inbox, /Needs_Action, /Done

---

## 🚀 Quick Start

### Step 1: Install Prerequisites

| Software | Download | Purpose |
|----------|----------|---------|
| **Claude Code** | [claude.com](https://claude.com/product/claude-code) | Primary reasoning engine |
| **Obsidian** | [obsidian.md](https://obsidian.md/download) | Knowledge base & dashboard |
| **Python** | [python.org](https://www.python.org/downloads/) | Watcher scripts (v3.13+) |
| **Node.js** | [nodejs.org](https://nodejs.org/) | MCP servers (v24+ LTS) |

### Step 2: Install Python Dependencies

Open a terminal and run:

```bash
cd H:\Hackthon-0\AI_Employee_Vault

# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
# source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 3: Open Vault in Obsidian

1. Open Obsidian
2. Click "Open folder as vault"
3. Select: `H:\Hackthon-0\AI_Employee_Vault`
4. You should see Dashboard.md, Company_Handbook.md, and Business_Goals.md

### Step 4: Start the File System Watcher

```bash
cd H:\Hackthon-0\AI_Employee_Vault\watchers

# Run the filesystem watcher
python filesystem_watcher.py --vault-path "H:\Hackthon-0\AI_Employee_Vault"
```

The watcher will:
- Monitor the `Inbox/Drop` folder for new files
- Create action files in `Needs_Action` when files are added
- Log activity to the `Logs` folder

### Step 5: Test with Claude Code

1. Open a new terminal
2. Navigate to the vault:
   ```bash
   cd H:\Hackthon-0\AI_Employee_Vault
   ```
3. Start Claude Code:
   ```bash
   claude
   ```
4. Try these prompts:
   - "Check the Needs_Action folder and process any pending items"
   - "Update the Dashboard.md with current stats"
   - "Review the Company_Handbook.md and summarize the key rules"

---

## 📁 Vault Structure

```
AI_Employee_Vault/
├── Dashboard.md              # Real-time summary (auto-updated)
├── Company_Handbook.md       # Rules of engagement
├── Business_Goals.md         # Quarterly objectives
├── requirements.txt          # Python dependencies
├── Inbox/                    # Raw incoming items
│   └── Drop/                 # Drop folder for filesystem watcher
├── Needs_Action/             # Items requiring AI processing
├── Plans/                    # AI-generated action plans
├── Pending_Approval/         # Actions awaiting human approval
├── Approved/                 # Approved actions ready for execution
├── Rejected/                 # Rejected actions
├── Done/                     # Completed tasks archive
├── Logs/                     # Audit logs and watcher logs
├── Briefings/                # CEO briefing reports
├── Files/                    # Stored files (auto-created)
└── watchers/
    ├── base_watcher.py       # Base class for all watchers
    └── filesystem_watcher.py # File system monitoring
```

---

## 🔧 How to Use

### Dropping Files for Processing

1. **Drop a file** into `Inbox/Drop/` folder
2. **Watcher detects** the new file within 5 seconds
3. **Action file created** in `Needs_Action/` with metadata
4. **Claude Code processes** the file when prompted
5. **Task moves to** `Done/` when complete

### Example Workflow

```bash
# 1. Drop a file
copy invoice.pdf "H:\Hackthon-0\AI_Employee_Vault\Inbox\Drop\"

# 2. Watcher creates action file automatically
# Check: AI_Employee_Vault/Needs_Action/FILE_invoice_*.md

# 3. Ask Claude to process
claude
> "Process all files in Needs_Action folder"

# 4. Claude reviews, categorizes, and takes action
# 5. Move completed task to Done folder
```

---

## 📝 Understanding the Components

### Watchers (The Senses)

Lightweight Python scripts that monitor data sources:

- **FileSystemWatcher** (Bronze): Monitors folder for new files
- **GmailWatcher** (Silver): Monitors Gmail for new emails
- **WhatsAppWatcher** (Silver): Monitors WhatsApp for messages

### Claude Code (The Brain)

The reasoning engine that:
- Reads action files from `Needs_Action/`
- Creates plans in `Plans/`
- Requests approval for sensitive actions
- Moves completed tasks to `Done/`

### Human-in-the-Loop (HITL)

For sensitive actions:
1. AI creates file in `Pending_Approval/`
2. You review and move to `Approved/` or `Rejected/`
3. AI executes approved actions

---

## 🔒 Security Best Practices

1. **Never commit credentials** - Use `.env` files (add to `.gitignore`)
2. **Run in DEV_MODE** during development
3. **Review all approvals** before moving to Approved folder
4. **Check logs regularly** in the `Logs/` folder

---

## 🐛 Troubleshooting

### Watcher not detecting files

1. Check the watcher is running (should show "Watching for new files")
2. Verify the Drop folder path is correct
3. Check `Logs/` folder for error messages

### Claude Code can't find files

1. Ensure you're in the vault directory: `cd AI_Employee_Vault`
2. Verify file permissions allow reading
3. Check that files exist in `Needs_Action/`

### Python import errors

```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Verify installation
python -c "import watchdog; print(watchdog.__version__)"
```

---

## 📈 Next Steps (Silver Tier)

Once Bronze is working, enhance with:

1. **Gmail Watcher** - Monitor emails automatically
2. **MCP Server** - Enable Claude to send emails
3. **Plan Generation** - Auto-create Plan.md for complex tasks
4. **Approval Workflow** - Full HITL for sensitive actions

---

## 📞 Support

- **Hackathon Guide**: `Personal AI Employee Hackathon 0_ Building Autonomous FTEs in 2026.md`
- **Weekly Meetings**: Wednesdays at 10:00 PM PKT
- **Zoom**: https://us06web.zoom.us/j/87188707642?pwd=a9XloCsinvn1JzICbPc2YGUvWTbOTr.1
- **YouTube**: https://www.youtube.com/@panaversity

---

## ✅ Bronze Tier Completion Checklist

- [ ] Obsidian vault opened successfully
- [ ] Dashboard.md displays correctly
- [ ] Company_Handbook.md readable
- [ ] Business_Goals.md configured
- [ ] Python dependencies installed
- [ ] Filesystem watcher running without errors
- [ ] Dropped file creates action file in Needs_Action
- [ ] Claude Code can read and process action files
- [ ] Completed tasks can be moved to Done folder

---

*Built with ❤️ for the Personal AI Employee Hackathon 0*
