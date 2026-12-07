# draw-request-check

Catch cap, total, holdback and net-due errors in a construction draw request CSV before it reaches a reviewer.

[![Checks](https://github.com/bde-labs/draw-request-check/actions/workflows/checks.yml/badge.svg)](https://github.com/bde-labs/draw-request-check/actions/workflows/checks.yml) ![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue) ![Zero Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen) ![MIT License](https://img.shields.io/badge/license-MIT-green)

## Quickstart

Run directly with `uvx` or install with `pipx` (Python 3.9+, zero dependencies):

```sh
# Run without installing
uvx --from git+https://github.com/bde-labs/draw-request-check draw-request-check DRAW.csv

# Or install as a CLI command
pipx install git+https://github.com/bde-labs/draw-request-check
draw-request-check DRAW.csv

# Or clone the repository and run the module on the bundled synthetic samples
git clone https://github.com/bde-labs/draw-request-check.git && cd draw-request-check
python3 -B -m draw_request_check samples/first-draw.csv
bash check
```

Output of `python3 -B -m draw_request_check samples/first-draw.csv` (exit code 0):

```text
summary: 0 findings in 3 item lines
```

Part of the output of `python3 -B -m draw_request_check samples/bad.csv` (exit code 1):

```text
line 1: request: request-cap: previous plus request is 601.00 but the cap is 600.00
line 2: adjusted: adjusted-not-above-request: adjusted 700.00 is above request 600.00
line 4: waived: waived-not-complete: waived line is not 100 percent complete
line 36: adjusted: totals: line 36 is 2000.00 but lines 1 to 35 sum to 4221.00
release: holdback: holdback: holdback 500.00 is outside 358.10 to 422.10
...
summary: 13 findings in 6 item lines
```

## Usage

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

## Contributing

Bug reports and rule ideas are welcome in [issues](https://github.com/bde-labs/draw-request-check/issues). Questions and usage notes go in [discussions](https://github.com/bde-labs/draw-request-check/discussions). Run `bash check` before you open a pull request; it runs the unit tests and the bundled samples.
