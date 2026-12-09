# my-agent-skills

Personal Agent Skills for Claude Code, Codex, and Antigravity. See [README.md](README.md) for installation and environment setup.

- `skills/ideate`, `skills/save-doc`, and `skills/recall` are shared. Keep their instructions and script references independent of the installing client's directory and tool names.
- `skills/sync-claude-sessions` and `hooks/` integrate with Claude Code. Preserve the existing session archive and hook entry points. Keep sync work bounded by the current session.
- Put portable skill metadata in `SKILL.md` and workflow detail alongside it. Keep Python scripts compatible with Python 3.10+ and the standard library. Scripts that need `skills/shared_utils.py` resolve the script path so junction and symlink installs can find it in the checkout.
- On Windows, use [tools/install-skills.ps1](tools/install-skills.ps1) to link the shared skills for Claude Code and Codex and refresh the Antigravity copies. Use a test vault or temporary folder when verifying changes that write files.
