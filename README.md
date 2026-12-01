# Rejection follow up pattern

A pattern note and a small runnable reference demo for running rejection follow up as a guided worklist where every item ends in a clear state. The pattern is drawn from leanx, an automated agent for pharmacy billing built by Nirmeet Rao and live at leanx-nirmeetrao77.replit.app. In leanx, guided worklists cover routine billing review, rejection follow up, and eligibility review, while prescription and claim records stay in the pharmacy approved system. He builds AI native products across healthcare, payments, and enterprise SaaS.

## The problem

A rejected item does not explain what should happen next. Some rejections come from a simple data entry error that can be corrected in house. Some wait on information that has not arrived yet. Some have already been tried enough times that another automatic retry would only repeat the same result. When those cases are handled the same way, items that are ready to move sit idle, items that are waiting get retried too early, and items that need a person never reach one.

The fix is to route every item by its reason and to give it exactly one outcome. Corrected means the cause is known and the fix is in hand, so the item is ready to go forward again. Waiting means a fact or a piece of information is still missing. Escalated means the attempt limit has been reached and a person needs to look. Nothing is left in an unnamed middle state.

## What the pattern requires

1. One queue holds the items to follow up, and intake rejects a duplicate item and an item with no identifier.
2. Each accepted item is routed on three facts only: its rejection reason, how many times it has already been attempted, and whether the missing information has been received.
3. An item that has reached the attempt limit is escalated to a person, whatever its reason.
4. An item with no recorded reason goes to waiting rather than to a guessed fix.
5. A data entry reason is corrected in house. A reason that needs outside information is corrected only when that information has arrived, and otherwise it waits.
6. The queue reports counts for each outcome, so a reviewer can see at a glance how much work is ready, how much is waiting, and how much needs a person.

## What the demo in this repository does

The demo folder contains a small reference demo in plain Python with no external packages and no network calls. It feeds 9 invented items into a rejection follow up queue. Seven items are accepted, and two are rejected, one as a duplicate item and one for a missing identifier. Of the seven accepted items, 3 end as corrected, 3 end as waiting, and 1 ends as escalated. All of its built in checks pass.

The docs folder holds the pattern note: why routing by reason matters, why an attempt limit protects the queue, why unknown reasons go to waiting instead of a guess, and what the demo does and does not model.

## What this is not

This demo is not the leanx product and it is not a billing system. It tracks invented item identifiers in memory only, and it holds no prescription records, no claim records, and no patient information. No metrics, users, or outcomes are claimed for leanx here, and all sample items and reasons are labelled invented. A real system would add the steps this demo does not model, such as live claim checks, durable storage, resubmission itself, and the billing rules of the queue itself. None of those are modeled here.

## Links

1. leanx: https://leanx-nirmeetrao77.replit.app
2. Portfolio: https://nirmeetrao.com
3. GitHub: https://github.com/Zaczee77
4. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
