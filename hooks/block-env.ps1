# PreToolUse hook: deny Claude Code access to .env files.
# Registered in settings.json against the Read, Edit, Write and Bash tools (see hooks/settings.snippet.json).
$ErrorActionPreference = 'Stop'

$payload = [Console]::In.ReadToEnd() | ConvertFrom-Json

function Deny {
    param([string]$Reason)
    @{
        hookSpecificOutput = @{
            hookEventName            = 'PreToolUse'
            permissionDecision       = 'deny'
            permissionDecisionReason = $Reason
        }
    } | ConvertTo-Json -Depth 5
    exit 0
}

# Matches ".env", "app.env", ".env.local", ".env.production", etc.
# Requires a literal dot before "env" so "environment", "venv" and "dotenv" are left alone.
# Excludes known-safe template/example suffixes, which conventionally hold placeholder values.
$pattern = '(?i)\.env\b(?!\.(example|sample|template|dist|defaults)\b)'

switch ($payload.tool_name) {
    { $_ -in @('Read', 'Edit', 'Write') } {
        if ($payload.tool_input.file_path -match $pattern) {
            Deny 'Blocked: Claude Code is not allowed to read or write .env files.'
        }
    }
    'Bash' {
        if ($payload.tool_input.command -match $pattern) {
            Deny 'Blocked: Claude Code is not allowed to access .env files via shell commands.'
        }
    }
}

exit 0
