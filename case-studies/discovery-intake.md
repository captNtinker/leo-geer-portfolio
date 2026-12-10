# Client discovery and case intake

## Problem

An operations interview produces useful notes, but a text or spreadsheet handoff makes it easy to lose the next action. A flaky connection creates a second problem: the person submitting the form may not know whether the first attempt went through.

## Design

1. Capture one real workflow example, where it breaks, and what a better result would look like.
2. Require a business name and a usable phone number or email.
3. Submit a stable draft identifier. Return a new case number only for a new submission; return the original case number on an identical retry.
4. Put the case in an owner-review queue. A receipt means the case was logged, not that work was approved or delivered.

The actual form remains private. The code in this portfolio is a separate, public-safe illustration of receipt and retry behavior. It does not call the production intake, dispatch a worker, or send messages.

## What I verified

- **Live form:** inspected the branded form at 390 px and 1280 px widths; confirmed navigation and validation, and checked that anonymous access to the private form was denied.
- **Isolated intake:** checked ticket creation, exact retry and a distinct submission against a disposable database. Confirmed that the new record waited for review and did not assign work automatically.
- **Public example:** covers a repeated request, a distinct submission, a changed request with the same key, missing data, and retry after reopening the database.

## Next step

Validate the downstream assignment separately. A healthy intake service, a case receipt, a completed artifact, and customer delivery are different milestones and should be reported separately.
