# Handoff Mode

A handoff captures the working state a fresh session needs to resume. Each new handoff on the
same topic supersedes the previous one and links back to it.

This mode is for session-to-session handoffs only. A handoff to another person (an API spec,
an onboarding guide for a teammate) is a regular doc: skip this file.

## Path and filename

- If the user names a handoff, open that document directly. When asked to find an earlier handoff, search the resolved project folder's `_session-handoff/` notes by filename and verify the topic in frontmatter.
- Continuing work: save in the same `_session-handoff/` folder as the newest match and reuse its
  topic slug (`spec-auth`, not a new name each time). This overrides Step 2's ranking
- New work: `<folder>/_session-handoff/`, where `<folder>` is what Step 2 picks; create it if
  missing. The `_` prefix keeps `suggest-path.py` from offering it for regular docs
- New filenames use `YYYY-MM-DD-NNN-<topic>-handoff.md`, for example
  `2026-12-09-002-combat-balance-handoff.md`. The sequence starts at `001` for each local date
  and each `_session-handoff/` folder, spans topics and agents, and reflects publication order.
  Sort filenames descending to find the latest numbered handoff.
- Keep legacy filenames and links. To find the latest handoff for a topic, check the date and
  sequence first. On the same date, numbered handoffs follow legacy notes. Among legacy notes
  on the same date, use modification time.

## Frontmatter

Step 4 frontmatter plus:

```yaml
topic: spec-auth
previous: "[[2026-12-09-001-spec-auth-handoff]]"   # filename stem of the latest handoff on this topic; omit if none
tags:
  - handoff
```

Do not edit the previous handoff; the `previous` link is the chain.

## Sections

Write in the session's language. Every section is required; write "없음" rather than drop one.

1. **지금 상태** — table per repo: branch, HEAD commit, PR (number + draft/open/merged),
   what is pushed vs local only. Then deployed envs, running local stacks, and the last
   verification run with its result (tests passed/failed, and which failures pre-existed)
2. **이번 세션 결정 (사용자)** — table: topic | decision. Only what the user decided or
   confirmed, including "the agent must not do X" rules
3. **다음 할 일** — numbered, in execution order. First item is what to run before anything
   else (e.g. `git fetch` and rebase the three repos). Mark items blocked on the user
4. **함정·메모** — facts that cost time to find this session and must not be re-derived:
   environment quirks, wrong turns, commands that look right but fail
5. **재개 프롬프트** — one code block the user pastes to start the next session:
   ```
   <topic> 이어서 진행해. vault의 workspace/{{HANDOFF_PATH}} 핸드오프를 먼저 읽고, <first step>.
   ```

## Before writing

Collect facts, don't recall them: run `git -C <repo> status -sb`, `git -C <repo> log -1 --oneline`,
and `gh pr list --head <branch>` for each repo touched this session.

Then continue with Step 3 (destination) and Step 4 (save). Step 3 shows the `previous` handoff too.

## Publish

Draft the complete note as UTF-8 Markdown in a temporary location outside the vault. Use the
local date in frontmatter and leave `{{HANDOFF_PATH}}` in the resume prompt. Run the helper from
this skill's directory with the authorized destination:

```text
python scripts/write-handoff.py --docs-dir "<verified vault workspace>" --folder "<project>/_session-handoff" "<temporary draft>"
```

The helper assigns the next sequence, inserts the final path relative to the vault workspace,
and publishes a new file. Read the returned path back and give the user that link and its
resume prompt. When explicitly editing an existing handoff, edit its existing path in place.
