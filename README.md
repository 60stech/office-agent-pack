# Office Agent Pack — 60s Tech

**English** | [Italiano](README.it.md)

Free Claude Code plugin for guided office work: **email, meeting minutes, quotes, documents, deadlines, data checks and privacy**, with human review before anything is sent, paid, signed or filed.

Not a magic autonomous agent: structured workflows, prompts, templates and checklists so output is verifiable.

## Install in one command

Requires Claude Code v2.1.292+ for one-command form:

```bash
claude plugin install office-agent-pack --marketplace 60stech/office-agent-pack
```

Older versions:

```bash
claude plugin marketplace add 60stech/office-agent-pack
claude plugin install office-agent-pack@60stech
```

Update: `claude plugin update office-agent-pack@60stech` · Remove: `claude plugin uninstall office-agent-pack@60stech`

## Use

Ask in plain words, e.g.:

```text
Use office-agent-pack: summarize this email thread, extract actions/deadlines, draft reply. Do not send.
Turn these notes into minutes with task/owner/due/status. Mark missing data [TO VERIFY].
Build a quote from templates/quote.csv and show arithmetic.
Extract deadlines with source and certainty.
Privacy-check this text before I share it.
```

Agents: `office-checker-haiku` fast read-only checks, `office-assistant-sonnet` drafts/tables, `office-reviewer-opus` risky quote/document/privacy review.

Optional local scripts (Python 3 stdlib, read-only check):

```bash
python3 scripts/check_csv.py examples/fake-data.csv
python3 scripts/quote_calc.py
```

## Human gate and privacy

- AI prepares; human approves before send/pay/sign/file/delete/share.
- Facts vs assumptions separated; uncertain items marked [TO VERIFY].
- Mask tax codes, IBAN, health/financial data and credentials; use fake data first.
- Summaries are not legal, tax or accounting advice.
- Quote arithmetic shows assumptions; verify prices, VAT/tax and validity.

## What's inside

```text
.claude-plugin/plugin.json       manifest
.claude-plugin/marketplace.json  marketplace catalog
skills/office-agent-pack/        main workflow skill EN/IT
agents/                          Haiku checker, Sonnet assistant, Opus reviewer
prompts/                         email, minutes, quote, document, deadlines, privacy
templates/                       quote/minutes/deadlines CSV EN+IT
examples/                        fake data only
scripts/                         read-only CSV check + quote arithmetic example
LICENSE                          MIT
```

## Verify before installing (this plugin included)

A skill/plugin is instructions an agent will follow, and this pack includes two small Python scripts.

1. Read `skills/office-agent-pack/SKILL.md`, `agents/*.md`, manifests and `scripts/*.py` first.
2. Check tools: checker/reviewer read-only; assistant can Edit/Write drafts. No network, downloads, hooks, MCP servers, secret requests in v0.1.0.
3. Scripts: stdlib only; `check_csv.py` reads CSV and prints warnings; `quote_calc.py` prints example arithmetic. No writes/network/subprocesses.
4. Public repo, commits/releases, MIT license; pin a tag if you need fixed version.
5. Test in a copy/test project with fake data; back up `.claude` settings.
6. Never paste credentials or unredacted sensitive documents into public chatbots.

If you cannot explain what a plugin does, which tools it needs and where data goes, do not install it.

## Sources
Claude Code plugin/marketplace and skills documentation. More guides/videos: https://60stech.it
