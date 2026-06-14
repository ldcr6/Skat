# Skat CLI Skill

> Teach your AI agent to configure, manage, and use Skat — an intelligent learning platform — entirely through the command line.

## When to Use

Use this skill when the user wants to:
- Set up or configure Skat
- Chat with Skat or run a capability (deep solve, quiz generation, deep research, math animation)
- Create, manage, or search knowledge bases
- Manage TutorBot instances
- View or manage learning memory, sessions, or notebooks
- Start the Skat API server

## Prerequisites

- Python 3.11+
- Skat installed: `pip install skat` for the full Web app, `pip install skat-cli` for CLI-only, or `pip install -e .` from a source checkout
- Run `skat init` for first-time interactive setup (configures LLM, embedding, and search providers under `data/user/settings`)

## Commands

### Chat & Capabilities

```bash
# Interactive REPL
skat chat
skat chat --capability deep_solve --kb my-kb --tool rag --tool web_search

# One-shot capability execution
skat run chat "Explain Fourier transform"
skat run deep_solve "Solve x^2 = 4" --tool rag --kb textbook
skat run deep_question "Linear algebra" --config num_questions=5
skat run deep_research "Attention mechanisms" --kb papers
skat run math_animator "Visualize a Fourier series"

# Options for `run`:
#   --session <id>         Resume existing session
#   --tool/-t <name>       Enable tool (repeatable): rag, web_search, code_execution, reason, brainstorm, paper_search
#   --kb <name>            Knowledge base (repeatable)
#   --notebook-ref <ref>   Notebook reference (repeatable)
#   --history-ref <id>     Referenced session id (repeatable)
#   --language/-l <code>   Response language (default: en)
#   --config <key=value>   Capability config (repeatable)
#   --config-json <json>   Capability config as JSON
#   --format/-f <fmt>      Output format: rich | json
```

### Knowledge Bases

```bash
skat kb list                              # List all knowledge bases
skat kb info <name>                       # Show knowledge base details
skat kb create <name> --doc file.pdf      # Create from documents (--doc repeatable)
skat kb add <name> --doc more.pdf         # Add documents incrementally
skat kb search <name> "query text"        # Search a knowledge base
skat kb set-default <name>                # Set as default KB
skat kb delete <name> [--force]           # Delete a knowledge base
```

### TutorBot

```bash
skat bot list                             # List all TutorBot instances
skat bot create <id> --name "My Tutor"    # Create and start a new bot
skat bot start <id>                       # Start a bot
skat bot stop <id>                        # Stop a bot
```

### Memory

```bash
skat memory show [summary|profile|all]    # View learning memory
skat memory clear [summary|profile|all]   # Clear memory (--force to skip confirm)
```

### Sessions

```bash
skat session list [--limit 20]            # List sessions
skat session show <id>                    # View session messages
skat session open <id>                    # Resume session in REPL
skat session rename <id> --title "..."    # Rename a session
skat session delete <id>                  # Delete a session
```

### Notebooks

```bash
skat notebook list                        # List notebooks
skat notebook create <name>               # Create a notebook
skat notebook show <id>                   # View notebook records
skat notebook add-md <id> <file.md>       # Import markdown as record
skat notebook replace-md <id> <rec> <f>   # Replace a markdown record
skat notebook remove-record <id> <rec>    # Remove a record
```

### System

```bash
skat config show                          # Print current configuration
skat plugin list                          # List registered tools and capabilities
skat plugin info <name>                   # Show tool/capability details
skat provider login <provider>            # OAuth login (openai-codex, github-copilot)
skat serve [--port 8001] [--reload]       # Start API server
```

## REPL Slash Commands

Inside `skat chat`, use these:

| Command | Effect |
|:---|:---|
| `/quit` | Exit REPL |
| `/session` | Show current session id |
| `/new` | Start a new session |
| `/tool on\|off <name>` | Toggle a tool |
| `/cap <name>` | Switch capability |
| `/kb <name>\|none` | Set or clear knowledge base |
| `/history add <id>` / `/history clear` | Manage history references |
| `/notebook add <ref>` / `/notebook clear` | Manage notebook references |
| `/refs` | Show active references |
| `/config show\|set\|clear` | Manage capability config |

## Typical Workflows

**First-time setup:**
```bash
cd Skat
pip install -e .
skat init    # Interactive guided setup
```

**Daily learning:**
```bash
skat chat --kb textbook --tool rag --tool web_search
```

**Build a knowledge base from documents:**
```bash
skat kb create physics --doc ch1.pdf --doc ch2.pdf
skat run chat "Explain Newton's third law" --kb physics --tool rag
```

**Generate quiz questions:**
```bash
skat run deep_question "Thermodynamics" --kb physics --config num_questions=5
```
