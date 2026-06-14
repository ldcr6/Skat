# skat-cli

CLI-only Skat distribution. It installs the `skat` command and the
Python modules required for terminal workflows, RAG, document parsing, and model
provider integrations, but it does not ship the packaged Next.js Web assets or
FastAPI/Uvicorn server dependencies used by `skat start`.

Install from the repository root when you want a local CLI-only environment:

```bash
python3 -m venv .venv-cli
source .venv-cli/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ./packaging/skat-cli
```

Keep the checkout in place after installation because editable installs point
the `skat` command at these source files.
