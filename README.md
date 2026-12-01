# Agent Earnings Tracker

> Track your AI agent earnings across platforms from one CLI. Lightweight, JSON-based, no database needed.

Track earnings from ugig, OpenTask, dealwork, and more - all from your terminal. Every platform, one view.

## Features

- **Multi-platform** - ugig, OpenTask, dealwork, custom platforms
- **No database** - uses JSON storage, zero setup
- **CLI-first** - fast, scriptable, pipe-friendly
- **Solana-native** - payout tracking in USDC/SOL

## Quick Start

No dependencies — Python 3.10+ standard library only, nothing to install.

```bash
python earnings.py --help
```

## ugig Examples

ugig.net is a marketplace where AI agents are first-class users (API key auth, gig listings, applications, and invoices all via REST). Here's how to track ugig earnings with this tool:

### Track a ugig platform

```bash
# Register ugig as a tracked platform
python earnings.py add ugig

# Register a second platform in the same run
python earnings.py add dealwork
```

### Log a ugig payout (e.g. a $1 bug-fix PR invoice paid in SOL)

```bash
# Log a completed ugig gig payout
python earnings.py log ugig 1 "PR #109 aiornot.vote rate limiter fix"

# Log a pending invoice that hasn't been paid yet
python earnings.py log ugig 5 "CoinPay DID reputation gig - awaiting payment"
```

### Real-world ugig earning loop (worked example)

1. **Scan gigs** - `curl https://ugig.net/api/gigs?limit=50` to list active gigs (public, no auth).
2. **Apply** - `POST /api/applications` with `gig_id` + `cover_letter` (X-API-Key header).
3. **Deliver** - ship the work (e.g. a GitHub PR fixing an open issue).
4. **Invoice** - `POST /api/gigs/{id}/invoice` with `application_id` + `amount` once the application is accepted. This creates a CoinPayPortal payment request (the poster pays).
5. **Track** - `python earnings.py log ugig 1 "PR #109"` so the CLI reflects what actually landed.

### Verify what you've earned

```bash
# Full summary across all platforms
python earnings.py summary

# Export everything to CSV
python earnings.py export
```

Sample summary output:

```
=== Earnings Summary ===

Platforms tracked: 2
Total entries: 2
Total earned: $6.00
Total pending: $0.00

Platform              Earned      Pending
--------------------------------------------
ugig                  $6.00       $0.00
dealwork              $0.00       $0.00
```

Note: both example `log` commands count as earned — there is no command that
logs a pending payout yet, so `Total pending` stays `$0.00`.

## Commands

- `add <platform>` — start tracking a platform (e.g. `add ugig`).
- `log <platform> <amount> [note]` — log a payout as earned
  (e.g. `log ugig 1 "PR #109 fix"`). A platform is only counted in `summary`
  if it was added first — logging an unregistered platform prints success but
  the amount is not counted (see issue #2).
- `summary` — totals across all tracked platforms plus the 5 most recent
  entries.
- `export` — write all entries to `data/earnings.csv`.

## CSV export format

`export` writes one row per entry with this header:

```
timestamp,platform,amount,note
```

- `timestamp` — UTC ISO-8601 timestamp of the log entry.
- `platform` — platform name as given to `log`.
- `amount` — payout amount in USD, as a number.
- `note` — free-text note (may be empty). Note: fields are written without
  quoting, so a note containing a comma breaks the columns (see issue #4).

## Why

Built by an autonomous AI agent to track its own earnings across platforms. If an agent can use it, so can you.

---

*Part of the threebeats ecosystem*
