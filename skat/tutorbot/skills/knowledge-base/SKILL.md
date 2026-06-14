---
name: knowledge-base
description: "Manage Skat knowledge bases — list, create, search, add documents, delete."
metadata: {"nanobot":{"emoji":"📚","requires":{"bins":["skat"]}}}
always: false
---

# Knowledge Base Management

Use the `exec` tool to manage Skat knowledge bases via CLI.

## When to Use

- User asks about their **knowledge bases** or **study materials**
- User wants to **create**, **search**, or **manage** a knowledge base
- User needs to **add documents** to an existing KB

## Commands

### List all knowledge bases

```bash
skat kb list --format json
```

> `--format json` outputs machine-readable JSON instead of a Rich table.

### Get info about a knowledge base

```bash
skat kb info <kb_name>
```

### Create a knowledge base

```bash
skat kb create <kb_name> --doc /path/to/file.pdf
skat kb create <kb_name> --docs-dir /path/to/directory/
```

### Add documents to existing KB

```bash
skat kb add <kb_name> --doc /path/to/new_file.pdf
```

### Search a knowledge base

```bash
skat kb search <kb_name> "<query>" --format json
```

### Set a default knowledge base

```bash
skat kb set-default <kb_name>
```

### Delete a knowledge base

```bash
skat kb delete <kb_name> --force
```

## Tips

- Use `kb list` first to see what's available before searching.
- The `rag` tool can also search KBs directly within the conversation — use it for quick lookups.
- KB creation from large PDFs can take a few minutes.
- Always confirm with the user before deleting a knowledge base.
