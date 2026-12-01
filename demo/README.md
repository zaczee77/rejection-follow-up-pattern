# Demo: rejection follow up flow

A small reference demo of the rejection follow up flow behind leanx guided worklists: each rejected item is routed by its reason, its attempt count, and whether the information it needs has arrived, and each accepted item ends as corrected, waiting, or escalated.

## How to run it

From the repository root, or from this folder:

```
python3 demo/rejection_demo.py
```

Plain Python, no external packages, no network calls.

## What it does

1. It feeds 9 invented items into a rejection follow up queue.
2. It accepts 7 items and rejects 2 at intake, one as a duplicate item and one for a missing identifier.
3. It routes each accepted item on three facts: its rejection reason, how many times it has already been attempted, and whether the missing information has been received.
4. It reports 3 items as corrected, 3 as waiting, and 1 as escalated, with the outcome for each item printed by identifier.
5. All of its built in checks pass.

## What it printed when it was tested

Items received 9, items accepted 7, corrected 3, waiting 3, and escalated 1. Rejection reasons were duplicate item and missing identifier. R001, R002, and R007 were corrected, R003, R004, and R006 were waiting, and R005 was escalated. All checks passed.

## What the sample data is

Every item identifier, reason, attempt count, and information value in `rejection_demo.py` is invented sample data written only to exercise the flow. Nothing here is a real prescription, a real claim, a real plan, or real product behaviour. A real system would add live claim checks, durable storage, resubmission itself, and the billing rules of the queue itself. None of that is modeled here, and the demo calls no network.

## Files

1. `rejection_demo.py`: the demo. The queue class, the intake rules, the routing rules, the sample items, and the built in assertions.
2. `README.md`: this file.
