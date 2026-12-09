# my-agent-skills

Personal Agent Skills for Claude Code, Codex, and Antigravity.

| Skill | What it does |
| --- | --- |
| `ideate` | Explore ideas and weigh design choices. |
| `save-doc` | Save documents and session handoffs to an Obsidian vault. |
| `recall` | Resume handoffs from any agent. Also reads archived Claude Code sessions when an archive is configured. |
| `sync-claude-sessions` | Export Claude Code conversations to Obsidian, including daily notes and session metadata. |

## Windows installation

From the checkout, run:

```powershell
pwsh -NoProfile -File tools/install-skills.ps1
```

The installer links `ideate`, `save-doc`, and `recall` into `~/.claude/skills` and
`~/.agents/skills`. It copies them into `~/.gemini/config/skills` for Antigravity App
and CLI. Run it again after editing or pulling changes to refresh the Antigravity copies.
Use Claude Code v2.1.277 or later for direct `AGENTS.md` support.

## Manual installation

Link the shared skill folders from `skills/` into the corresponding global skill directory,
or copy the folders and `skills/shared_utils.py` together into that directory. Use real folders
for Antigravity if the client skips links. Claude's export skill and hooks have a separate
[session sync setup](skills/sync-claude-sessions/workflows/setup.md).

## Vault setup

Use Python 3.10+ for the document and recall helpers. Give the agent your verified vault
workspace path or set `DOCS_DIR` to it. Windows users can pass that path as `--docs-dir`
without Git Bash or an env file. Opening handoffs and listing them in `recall` work with
the Markdown files alone.

New handoff filenames use `YYYY-MM-DD-NNN-<topic>-handoff.md`. Each folder starts at `001`
each day. A higher number means a later handoff in that folder and day. Read the
[handoff workflow](skills/save-doc/handoff.md) for the resume prompt and links to earlier notes.

Set `VAULT_SESSIONS_DIR` only if using the archived session modes. Topic search can optionally
use [ir](https://github.com/vlwkaos/ir) or the Obsidian CLI when configured.

## Claude Code hooks

Follow the [session sync setup](skills/sync-claude-sessions/workflows/setup.md) for live exports.
The optional `hooks/fluent-korean-subagent.py` hook adds your Korean output style to mostly
Hangul subagent prompts. To enable it, place it under `~/.claude/hooks/` and register
`python3 ~/.claude/hooks/fluent-korean-subagent.py` as a `PreToolUse` hook for `Agent`.

## License

MIT
