# JunkieAnalytics

**Inventory and brew planning for small craft breweries, with an AI assistant that says when it doesn't know.**

Small breweries often run on paper invoices, spreadsheets and memory. JunkieAnalytics turns a photo of a supplier invoice into reviewed stock,
then answers the question that matters on brew day: *can we brew this, and if not, what are we short of?*

> **Status:** in development. The backend runs on a private staging server with made-up data. There are no customers yet, and the app screens are being designed.
> This repository began as the first prototype, which you can still see in the commit history. In November 2026, development moved to a private
> repository, where the security, data handling and calculations were reworked. This page explains the product today, with a small sample you can run.

## What's built so far

| Feature | What it does |
|---|---|
| **Read an invoice or recipe** (in testing) | AI reads the photo or file. A person confirms anything missing or uncertain before stock changes |
| **Keep stock honest** | Receipts, usage, waste, counts and corrections, each with who, when and why |
| **Check a brew** | Compares a recipe with stock across units: enough, short, or can't be confirmed, with the reason |
| **Ask in plain language** | An assistant built on Claude that uses the brewery's own records. Tested code does the math, not the AI |

**Next:** low-stock levels, then sales and spending imports, then what each beer really costs.

## How it fits together

```mermaid
flowchart LR
  A[Phone or web app<br/>planned] --> B[Python API<br/>Flask]
  B --> C[(PostgreSQL<br/>row-level security)]
  B --> D[Assistant<br/>Claude with read-only tools]
  B --> E[Document reader<br/>AI, then human review]
  D --> F[Brew calculations<br/>tested Python]
  F --> C
```

## Decisions I'd be glad to talk about

- **Unknown is never zero.** A missing unit or an unconfirmed match gives "can't confirm", never "enough". A confident wrong answer can cost a batch.
- **The AI doesn't do the math.** It chooses a read-only tool, and ordinary tested code does the calculation.
- **A person approves what the AI reads.** Missing values are flagged for review, not filled in with a guess.
- **The database separates breweries too.** The assistant reads with the signed-in person's own access, so one brewery can't see another's records.
- **Staging before production.** Each change has a plan, tests, a way back and a separate go-ahead.

About 1,050 automated tests run without a network connection. For recent features, I also break key rules on purpose to check that a test notices.

## Try the sample

[`brew_check.py`](brew_check.py) is a simplified example, written for this page, of the "unknown is never zero" rule. It needs only Python 3.11 or later.

Its tests are in [`test_brew_check.py`](test_brew_check.py). Download both files, then run:

```bash
python -m unittest -v
```

## My role

I'm Brady Fox. I work in a brewery, and I started this to fix problems I see there. I set the product direction, scope and priorities, make the design and
risk decisions, and run the staging releases. I build with AI coding tools, mainly Claude Code, and review the work through plans, tests and staging checks.

**Built with:** Python, Flask, PostgreSQL (Supabase), Claude, Gemini, Render, GitHub Actions. FlutterFlow is planned for the app.

© 2026 Brady Fox. Shared for viewing; all rights reserved.
