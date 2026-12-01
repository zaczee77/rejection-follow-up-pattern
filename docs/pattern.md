# Rejection follow up pattern

## The idea in one paragraph

Rejection follow up is a routing job. Each rejected item arrives with a reason, a count of attempts already made, and a note on whether the information it needs has arrived. The routing gives each item exactly one named outcome. Corrected means the cause is known and the fix is in hand. Waiting means something the item needs is still missing. Escalated means the item has been attempted enough times that a person should decide what happens next. The pattern is drawn from leanx, where rejection follow up runs as one of the guided worklists for pharmacy billing, while the underlying records stay in the pharmacy approved system.

## Why routing by reason matters

The same outcome word, rejected, covers very different next steps. A data entry error needs a correction. A missing information rejection needs the information. A prior authorization rejection needs that process to finish. Treating all three as one pile means the easy fixes wait behind the hard ones and the hard ones get retried before they can succeed. Routing by reason turns one pile into three clear queues of work.

## Why an attempt limit matters

Retrying an item that keeps failing does not make it more likely to succeed. It only spends time and hides the fact that the item needs a different decision. An attempt limit makes that point explicit. Once an item reaches the limit, it leaves the automatic flow and goes to a person, even when its reason looks simple. In the demo the limit is three attempts, and that number is illustrative only.

## Why unknown goes to waiting

A follow up should never turn a missing reason into a guessed fix. When no reason is recorded, the honest outcome is waiting. Waiting is not a failure state. It is the state that says the item is real, it is in the queue, and it will be routed when its reason is known.

## Rules the demo enforces

1. Intake accepts each item identifier once. A repeated identifier is rejected as a duplicate item, and a blank identifier is rejected as a missing identifier.
2. Routing reads three facts per item: the rejection reason, the attempt count, and whether the needed information has been received.
3. An attempt count at the limit gives the outcome escalated, whatever the reason.
4. No recorded reason gives the outcome waiting.
5. A data entry reason gives the outcome corrected. Any other reason gives corrected only when the needed information has been received, and waiting when it has not.
6. Every accepted item receives exactly one outcome, and the queue counts each outcome.

## What the demo shows, and what it does not show

The demo shows the routing at miniature scale: 9 items received, 7 accepted, 2 rejected at intake, 3 corrected, 3 waiting, and 1 escalated, with all checks passing. It does not show the leanx product, live claim checks, durable storage, resubmission, or any real billing work, and it claims no usage or quality result. It is a reference implementation of the routing flow, written in plain Python with no external packages.

## Where the pattern fits

The pattern fits any follow up queue where items fail for different reasons and where retrying without a change would only repeat the failure. Pharmacy billing rejection follow up is the example on his record, through leanx. The same shape would fit other guided queues where each failed item needs a reason, a limit, and one clear next state.

## Links

1. leanx: https://leanx-nirmeetrao77.replit.app
2. Portfolio: https://nirmeetrao.com
3. GitHub: https://github.com/Zaczee77
4. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
