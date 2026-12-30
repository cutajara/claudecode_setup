# claudecode_setup

Personal Claude Code setup, packaged as the `cutajara-toolkit` plugin: shared
agents, a `.env` access guard hook, and a Python package documentation MCP tool,
installable by anyone on the team.

## Install

```
/plugin marketplace add cutajara/claudecode_setup
/plugin install cutajara-toolkit@cutajara-claude-marketplace
```

Then restart Claude Code (or run `/reload-plugins`) to pick up the agents, hook,
and MCP tool.

To update later, after new changes are pushed:

```
/plugin marketplace update cutajara-claude-marketplace
/plugin update cutajara-toolkit@cutajara-claude-marketplace
```

## What's included

### Agents

`agents/` — invoke with `@agent-cutajara-toolkit:<name>` or let Claude pick them up automatically:

- `code-reviewer` — reviews a diff for debug artifacts, docs, security, error handling, tests, logging, hallucinated imports.
- `code-teacher` — mentoring-style feedback on a change.
- `docstring-writer` — adds Google-style docstrings/type hints to Python files.
- `pytest-writer` — writes and runs pytest tests for a Python file.

### MCP tool

The `cutajara-tools` MCP server exposes `query_package_documentation` for
inspecting a module or object using the Python environment where it is installed.
It accepts the Python executable path (`run_directory`), inspection operation
(`inspect_function`: `getdoc`, `signature`, `getsource`, or `getfile`), module
name (`module_input`), and optional object name (`function_input`). For example,
to inspect the signature of `pandas.DataFrame`, use
`query_package_documentation(".\\.venv\\Scripts\\python.exe", "signature", "pandas", "DataFrame")`.
`signature` requires an object name.

The server is configured in `.mcp.json` and runs with `python`, so install
FastMCP into the Python environment that command uses:

```
python -m pip install fastmcp
```

### Skills
**readme-format** defines a standard structure for writing a README.md


### Hooks

`hooks/hooks.json` registers a `PreToolUse` hook (`hooks/block-env.ps1`) that denies Claude
Code access to `.env` files — via `Read`, `Edit`, `Write`, or a `Bash` command referencing one
(e.g. `cat .env`). Known-safe template/example variants (`.env.example`, `.env.sample`,
`.env.template`, `.env.dist`, `.env.defaults`) are allowed through, since they conventionally
hold placeholder values rather than real secrets.

This hook currently assumes a Windows/PowerShell environment.

## Repo layout

This repo doubles as both the plugin and its marketplace (`.claude-plugin/plugin.json` +
`.claude-plugin/marketplace.json` at the root, with the marketplace's one entry pointing back
at `.`).

## Developing

Validate after changes:

```
claude plugin validate .
```

Load the local copy without installing, to test edits before pushing:

```
claude --plugin-dir .
```
