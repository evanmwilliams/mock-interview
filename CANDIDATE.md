# FriendlyBank — Engineer Takeaway

Welcome. You're looking at the FriendlyBank internal service — accounts, deposits, withdrawals, transfers, a tiered monthly fee, and a transaction ledger. The layout:

```
bank/
  models.py     # Account, Transfer, LedgerEntry
  service.py    # BankService — the main API
  fees.py       # fee schedule
  ledger.py     # audit log
  cli.py        # small demo
tests/          # pytest suite
```

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest
```

You have ~60–75 minutes. There are two parts. Don't dwell — move quickly and ask questions.

---

## Part 1 — Bug hunt (~25 min)

Support has forwarded three client complaints from this week. For each, figure out what's actually broken, fix it, and make sure the relevant test passes.

Some of these complaints already correspond to failing tests. One does not — you'll need to reproduce it yourself before fixing it.

### Ticket #1 — Alice W.
> *"I opened an account and deposited a hundred dimes to round it off to ten dollars. My balance is $9.9999999... I want my pennies."*

### Ticket #2 — Bob T.
> *"I tried to send $500 to a friend's savings account. The transfer failed — he told me his account's been frozen — but my checking balance is still down $500. Where's my money?"*

### Ticket #3 — Carol D.
> *"I keep exactly $10,000 in checking specifically to avoid the $5 maintenance fee (per your terms of service). You're charging me anyway."*

---

## Part 2 — Batch transfers with dependencies (~30 min)

Product wants a new endpoint: `BankService.batch_transfer(transfers)`. A client submits a list of `Transfer` objects; each may declare `depends_on` — a list of `transfer_id`s in the same batch that must execute **before** it.

The motivating scenario: *"payroll lands at Alice → rent goes out to the landlord → leftover sweeps to savings."* The savings sweep can't run until rent has run; rent can't run until payroll has landed.

Scaffolding is already in place:
- `Transfer.depends_on: list[str]`
- `BankService.batch_transfer` stub raising `NotImplementedError`
- Failing tests in `tests/test_batch_transfer.py`

A naïve, unordered implementation will fail — intermediate accounts run out of funds. The specs are deliberately incomplete; ask questions about the edges.

---

## Ground rules
- Don't worry about efficiency, concurrency, or optimization.
- Readability over cleverness.
- Ask "why" and "what if" freely. The specs leave things unsaid on purpose.
