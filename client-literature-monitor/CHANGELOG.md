# Changelog

## 0.2.3 — 2026-11-26
- Description is one sentence of at most 60 characters (the skill index clips longer ones); the trigger text it carried moved into a `## When to Use` section, nothing dropped (Hermes skill linter).
- A client's practice name is replaced with a neutral example in SKILL.md (it was named although the description said withheld).

## 0.2.2 — 2026-11-15
- Security redaction: practice name, digest address, cron id and node names genericized; no functional change.

## 0.2.1 — 2026-11-02
- scripts/config.example.json: deployment config template (client #2 = copy + edit, no script change).

## 0.2.0 — 2026-10-31
- Two-phase state: new items pending -> delivered only after --confirm-delivered
  (agent runs it post-email). Crashes can no longer lose papers; pending re-offers.
- Pagination past retmax (cap 200) with TRUNCATED error; no silent drops.
- Throttled E-utilities client (1 req/s) with 429/5xx backoff — retry honestly,
  never silently drop.
- JSON config file (env LITERATURE_MONITOR_CONFIG / beside state / cwd) replaces
  hand-edited constants; deployed script stays repo-identical.
- last_success_at heartbeat in state; dead cron distinguishable from quiet.
- Retraction/correction watch over delivered PMIDs.

## 0.1.0 — 2026-10-30
- First release: `theorem_literature_monitor.py` (PubMed E-utilities, case-DB-derived
  queries, seen-PMID dedupe, SOURCES UNKNOWN honesty, wakeAgent-false silence),
  cron prompt template. Reference deployment: one metabolic-health practice (name withheld), controller box,
  the weekly cron job (Mondays 07:30).
