# Draw request check

Use synthetic data only. This offline tool provides decision support for arithmetic and column rules; it does not inspect work or replace lender or inspector review. The CSV layout is this project's own, not a HUD or lender format.

`pct_complete` is cumulative percent complete, this project's inference from HUD's first-draw examples. `waived` is the user's declaration; the tool cannot see inspector acceptance or lien waivers. HUD counts Limited draws per contractor. The tool checks each supplied draw number only when `--program` is supplied. The form's page-2 certification says "a 110% holdback", while every other line says 10%; this tool uses the 10% figure from the release block and instructions.

For `--program standard`, all item lines must use the same draw number. A mismatch is reported as `draw-number-mismatch`. For `--program limited`, an optional `contractor_id` column groups item rows by the caller’s identifier. IDs are compared exactly after trimming whitespace and are never printed. Items with the same ID must have the same draw number. If any have draw number 4, each item in that group must be complete. When different draw numbers occur and any item has no ID, `contractor-scope-uncertain` requires manual review. A missing ID is permitted when all supplied draw numbers match. The caller must verify IDs and confirm completion for each contractor’s final draw; the tool cannot verify omitted work or identify an earlier final draw.

The `request-cap` check applies each item's ordinary cap even on a final draw. HUD-9746-A permits certain approved final-inspection reallocations of savings between items. This CSV does not record the approval or the available savings, so a `request-cap` finding can require manual review even when a reallocation is permitted. The tool cannot validate a reallocation or establish that a finding is a violation.

From this directory, run:

```
python3 -B -m draw_request_check [--program limited|standard] FILE
```

Use `-` for standard input. Exit 0 means no findings, 1 means findings, and 2 means an input or command error.

References: [HUD Mortgagee Letter 2026-06](https://www.hud.gov/sites/default/files/hudclips/documents/2026-06hsgml.pdf), [HUD Handbook 4000.1 Update 18](https://www.hud.gov/sites/default/files/Housing/documents/40001-hsgh-Update-18.pdf), and [form HUD-9746-A](https://www.hud.gov/sites/dfiles/OCHCO/documents/9746-A.pdf).
