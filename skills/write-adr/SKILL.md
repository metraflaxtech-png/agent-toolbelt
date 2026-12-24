---
name: write-adr
description: Turn a design discussion, RFC, or pull request into a short Architecture Decision Record. Use when a team needs to preserve a technical decision and the reasons behind it.
---

# Write an Architecture Decision Record

## Steps

1. Find existing ADRs and templates with `rg --files | rg -i '(adr|decision)'`. Follow the repository's location, numbering, and template. Check the latest records for decisions this one might supersede.
2. Read the source discussion, RFC, or pull request. Use the agreed decision date when recorded. Mark the status as proposed if the decision is still open. Keep missing dates or approvals visible as questions.
3. Explain the problem and constraints. Summarize the options people actually considered and the trade-offs behind the chosen option. If the source leaves an alternative, a rationale, or the final choice unclear, state the gap.
4. Record the benefits, costs, and follow-up work. Include owners or deadlines only when the source confirms them. Link to the discussion or change that supports the record.
5. Cross-check the decision, status, and consequences against the sources. Keep the record short enough to read before revisiting the decision.

## Output

Return the complete ADR using the repository template. If there is no template, use a title, date and status, Context, Decision, and Consequences. Put unresolved questions after the ADR so the record is ready to save.
