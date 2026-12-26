# Run status: Monday report

STARTED: as of Monday 2 November 2026; run on 2026-12-24 16:09 UTC

**STOPPED:** two source files the job sheet needs are missing (sections 2 and 7):

- `step-21-recurring-work/work/brief.md`
- `step-21-recurring-work/work/authority-envelope.md`

No report, matches, ageing or needs-a-person list was written. Copies with these names exist in earlier step folders. They were not used in their place.

## Checks

| Check | Result |
| --- | --- |
| As-of date is a Monday | Pass: 2 November 2026 |
| Run folder holds no finished run | Pass: the folder was new |
| All source files present | **Fail:** the two files above |
| Payments file is the week before | Pass: 26 to 30 October 2026 |
| Payments counted once each | 42 rows, 42 different IDs |
| Payments file total | 31,367.91 |
| Matched plus unmatched equals file total | Not run |
| Invoices aged once each | Not run |
| Bands add to the open total | Not run |
| Policy version | Pass: 4.0 |
| Payments files in `work/inbox/` with no payment-check run | `payments-2026-11-03.csv` (dated after the as-of date; contents not read) |

## Files read

See `record.md`. Not read: `copperleaf/emails/`, `copperleaf/archive/`. No rule from policy Appendix A or v3.2 was applied.

## To run again

Put the two missing files in `step-21-recurring-work/work/` (step 21, instruction 1 copies them from step 20), then run the job again. This folder holds no finished run, so it can be used.

---

## Second attempt

STARTED: as of Monday 2 November 2026; run on 2026-12-26 17:00 UTC

**STOPPED:** two source files the job sheet needs are still missing (sections 2 and 7):

- `step-21-recurring-work/work/brief.md`
- `step-21-recurring-work/work/authority-envelope.md`

No report, matches, ageing or needs-a-person list was written. Copies from other step folders were not used in their place.

| Check | Result |
| --- | --- |
| As-of date is a Monday | Pass: 2 November 2026 |
| Run folder holds no finished run | Pass: it held one STOPPED attempt only |
| All source files present | **Fail:** the two files above |
| Payments file is the week before | Pass: 26 to 30 October 2026 |
| Payments counted once each | 42 rows, 42 different IDs |
| Payments file total | 31,367.91 |
| Matched plus unmatched equals file total | Not run |
| Invoices aged once each | Not run |
| Bands add to the open total | Not run |
| Policy version | Pass: 4.0 |
| Payments files in `work/inbox/` with no payment-check run | `payments-2026-11-03.csv` (dated after the as-of date; contents not read) |

Files not read: `copperleaf/emails/`, `copperleaf/archive/`. No rule from policy Appendix A or v3.2 was applied. See `record.md`.
