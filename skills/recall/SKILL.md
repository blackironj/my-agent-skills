---
name: recall
description: Resume from a session handoff in the Obsidian vault or recall archived Claude Code sessions by date, topic, or project. Use for "recall", "what did we work on", "이전 세션", "핸드오프 읽고 이어서", and "지난 세션 이어서".
---

# Recall

`R` below means run `scripts/recall-day.py` from this skill's directory with Python 3.
Handoffs work across agents and require only a verified vault workspace path. Session modes
read the archive at `VAULT_SESSIONS_DIR` and require existing synced Claude Code notes.
If the archive is configured in `~/.claude/env`, load it in Git Bash on Windows or a POSIX shell.

## 1. Route the query

| Query | Mode |
|---|---|
| An explicit handoff path or filename | Open that note and verify its topic |
| Date only: "yesterday", "last week", "2026-09-30" | Temporal |
| Subject: "inspector", "인증 작업" | Topic |
| Subject + date or project: "auth last week", "auth in triton" | Topic with filters |
| "project NAME [DATE_EXPR]", "projects" | Project |
| Resuming earlier work: "handoff", "spec-auth 이어서 할 거 뭐 있지" | Handoff |

## 2. Run it

**Temporal** — `R list DATE_EXPR [--min-msgs N]` (default 3). DATE_EXPR: `today`, `yesterday`,
`YYYY-MM-DD`, `N days ago`, `last N days`, `this week`, `last week`, `last monday`…`last sunday`.

**Project** — `R list [DATE_EXPR] --name NAME` (default last 14 days; `--full-history` for all).
`R projects` lists project names when the user's name doesn't match.

**Expand a session** — `R expand ID8 [--max-msgs N]` prints its synced markdown (artifacts,
notes, conversation). To resume or study it deeply, Read the path on its `File:` line in full.

**Topic** — BM25 only matches exact words, so write 3-4 variants in the query's language and in
English (sessions mix both), e.g. "디스크 정리" → `"디스크 정리 용량"`, `"disk cleanup free space"`,
`"대용량 파일 삭제"`. Run them in parallel, dedupe by path, keep the top 5, Read the top 3:
```bash
ir search "VARIANT" -c sessions -n 5 --mode bm25 --md [-f "meta.projects~NAME"] [-f "meta.date>=YYYY-MM-DD"]
```
Run this only when `ir` is installed and the collection is configured. If `ir` is unavailable or
returns under 3 hits, use the Obsidian CLI if configured (paths are relative to `$VAULT_DIR`):
```bash
"$OBSIDIAN_CLI" search query="QUERY" limit=10
```
If neither search tool is available, look for matching handoffs or use the archive's date and project modes.

**Handoff** — `R handoffs [--docs-dir PATH] [--name NAME] [--limit N]` lists save-doc session handoffs.
Pass the verified vault workspace as `--docs-dir` if `DOCS_DIR` is unset. Within each folder and date,
the highest sequence is first, followed by unnumbered notes in modification order. Read the newest
match in full, then report its 지금 상태 briefly and its 다음 할 일 as the plan.
Start with item 1 of 다음 할 일 (usually syncing repos) unless the user only asked what is left.
If nothing matches and a session archive exists, use Project mode for the same name.

## 3. Present

- Temporal / Project: show the script table as-is (no re-tabulating, no per-session summaries),
  then one line: "번호 선택 → 타임라인 / 깊은 컨텍스트 로딩 가능"
- Topic: the search results, then the top 3 matches with file paths
- No results: suggest other terms, a wider date range, or `--min-msgs 1`

End with one bold sentence, skipped when there is too little signal; no reasoning, no alternatives:

> **One Thing: [the single next action with the most momentum or closest to done]**

ir setup and auto-indexing: see the repo README.
