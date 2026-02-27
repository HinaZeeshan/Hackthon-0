# Personal AI Employee Hackathon 0

## Project Overview

This is a **hackathon project** focused on building a "Digital FTE" (Full-Time Equivalent) — an autonomous AI employee that manages personal and business affairs 24/7. The architecture is **local-first, agent-driven, and human-in-the-loop**.

### Core Architecture

| Layer | Component | Purpose |
|-------|-----------|---------|
| **Brain** | Claude Code | Reasoning engine for planning and decision-making |
| **Memory/GUI** | Obsidian | Local Markdown vault for dashboard, tasks, and knowledge |
| **Senses** | Python Watchers | Monitor Gmail, WhatsApp, filesystems to trigger AI actions |
| **Hands** | MCP Servers | Model Context Protocol servers for external actions (email, payments, browser automation) |
| **Orchestration** | Python scripts | Scheduling, folder watching, process management |

### Key Features

- **Watcher Pattern**: Lightweight Python scripts run continuously, monitoring inputs and creating `.md` files in `/Needs_Action` folder
- **Ralph Wiggum Loop**: A Stop hook pattern that keeps Claude iterating until multi-step tasks are complete
- **Human-in-the-Loop (HITL)**: Sensitive actions require approval via file movement (`/Pending_Approval` → `/Approved` → `/Done`)
- **CEO Briefing**: Autonomous weekly audits generating revenue reports, bottleneck analysis, and proactive suggestions

## Project Structure

```
H:\Hackthon-0\
├── Personal AI Employee Hackathon 0_ Building Autonomous FTEs in 2026.md  # Main hackathon guide
├── QWEN.md                     # This file - project context
├── skills-lock.json            # Skill dependencies lock file
├── .gitattributes              # Git text file settings
└── .qwen/
    └── skills/
        └── agent-browser/      # Browser automation skill (Playwright via inference.sh)
            ├── SKILL.md        # Browser automation documentation
            ├── references/     # Detailed reference docs
            └── templates/      # Ready-to-use automation scripts
```

## Obsidian Vault Structure (To Be Created)

```
/Vault/
├── Dashboard.md              # Real-time summary of tasks, finances, metrics
├── Company_Handbook.md       # Rules of engagement for AI behavior
├── Business_Goals.md         # Quarterly objectives and key metrics
├── Inbox/                    # Raw incoming items
├── Needs_Action/             # Items requiring AI processing
├── Plans/                    # AI-generated action plans
├── Pending_Approval/         # Actions awaiting human approval
├── Approved/                 # Approved actions ready for execution
├── Rejected/                 # Rejected actions
├── Done/                     # Completed tasks archive
├── Logs/                     # Audit logs (YYYY-MM-DD.json)
└── Briefings/                # CEO briefing reports
```

## Building & Running

### Prerequisites

| Software | Version | Purpose |
|----------|---------|---------|
| [Claude Code](https://claude.com/product/claude-code) | Latest | Primary reasoning engine |
| [Obsidian](https://obsidian.md/download) | v1.10.6+ | Knowledge base & dashboard |
| [Python](https://www.python.org/downloads/) | 3.13+ | Watcher scripts & orchestration |
| [Node.js](https://nodejs.org/) | v24+ LTS | MCP servers & automation |
| [GitHub Desktop](https://desktop.github.com/download/) | Latest | Version control |

### Setup Commands

```bash
# Install Claude Code CLI
npm install -g @anthropic/claude-code

# Verify installation
claude --version

# Create Obsidian vault
mkdir AI_Employee_Vault
cd AI_Employee_Vault

# Set up Python environment (using uv)
uv init
uv add google-api-python-client playwright watchdog

# Install browser automation CLI
curl -fsSL https://cli.inference.sh | sh
infsh login
```

### Running Watchers

```bash
# Start Gmail watcher (example)
python gmail_watcher.py

# Start with process manager for persistence
npm install -g pm2
pm2 start gmail_watcher.py --interpreter python3
pm2 save
pm2 startup
```

### Ralph Wiggum Loop (Persistence Pattern)

```bash
# Start a Ralph loop for autonomous task completion
/ralph-loop "Process all files in /Needs_Action, move to /Done when complete" \
  --completion-promise "TASK_COMPLETE" \
  --max-iterations 10
```

## Development Conventions

### Coding Style

- **Python**: Use type hints, follow PEP 8, use `pathlib` for file operations
- **Shell scripts**: Use `set -euo pipefail` for safety
- **Markdown**: Follow Obsidian frontmatter conventions with YAML metadata

### Testing Practices

- **Dry-run mode**: All action scripts should support `--dry-run` flag
- **DEV_MODE flag**: Prevent real external actions during development
- **Sandbox accounts**: Use test accounts for Gmail, banking during development

### Security Rules

1. **Never commit credentials**: Use `.env` files (add to `.gitignore`)
2. **Environment variables**: Store API keys in env vars, not code
3. **Audit logging**: Log every action with timestamp, actor, target, result
4. **Rate limiting**: Implement max actions per hour
5. **HITL for sensitive actions**: Payments, new recipients, large amounts require approval

### File Naming Conventions

```
/Needs_Action/
  EMAIL_<message-id>_<date>.md
  WHATSAPP_<contact>_<date>.md
  FILE_<original-name>_<date>.md

/Plans/
  PLAN_<action>_<target>_<date>.md

/Pending_Approval/
  <ACTION>_<description>_<date>.md
```

## Key MCP Servers

| Server | Capabilities | Use Case |
|--------|-------------|----------|
| `filesystem` | Read, write, list files | Built-in for vault operations |
| `email-mcp` | Send, draft, search emails | Gmail integration |
| `browser-mcp` | Navigate, click, fill forms | Payment portals, web automation |
| `calendar-mcp` | Create, update events | Scheduling |
| Custom Odoo MCP | Accounting via JSON-RPC | Invoicing, payments (Gold/Platinum tier) |

## Hackathon Tiers

| Tier | Time | Deliverables |
|------|------|--------------|
| **Bronze** | 8-12 hrs | Obsidian vault, 1 watcher, Claude reading/writing, basic folders |
| **Silver** | 20-30 hrs | 2+ watchers, Plan.md generation, 1 MCP server, HITL workflow |
| **Gold** | 40+ hrs | Full integration, Odoo MCP, multiple MCPs, CEO briefing, Ralph loop |
| **Platinum** | 60+ hrs | Cloud deployment, Cloud/Local split, vault sync, 24/7 operation |

## Common Commands

```bash
# Check git status
git status && git diff HEAD && git log -n 3

# Run browser automation
infsh app run agent-browser --function open --session new --input '{"url": "https://example.com"}'

# Start all watchers with PM2
pm2 start orchestrator.py --interpreter python3
pm2 start gmail_watcher.py --interpreter python3
pm2 start whatsapp_watcher.py --interpreter python3
pm2 save
```

## Resources

- **Main Hackathon Guide**: `Personal AI Employee Hackathon 0_ Building Autonomous FTEs in 2026.md`
- **Browser Automation**: `.qwen/skills/agent-browser/SKILL.md`
- **Claude Code Chapter**: https://agentfactory.panaversity.org/docs/AI-Tool-Landscape/claude-code-features-and-workflows
- **MCP Introduction**: https://modelcontextprotocol.io/introduction
- **Agent Skills**: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview

## Weekly Research Meetings

- **When**: Wednesdays at 10:00 PM (first meeting: Jan 7th, 2026)
- **Zoom**: https://us06web.zoom.us/j/87188707642?pwd=a9XloCsinvn1JzICbPc2YGUvWTbOTr.1
- **YouTube**: https://www.youtube.com/@panaversity
