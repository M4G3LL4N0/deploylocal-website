# Project 034 bounded recurrence verification (2026-12-17)

## Finding
Project 034's scheduling model generated recurring plan occurrences for a synthetic request at `start date`, `+28 days`, and `+56 days`, while UI copy and the handoff described them as “monthly occurrences”. The deterministic calculation and tests (2027-02-01, 2027-03-01, 2027-03-29) were consistent with a 28-day cycle, but the wording “monthly” was not semantically equivalent to calendar months.

## Decision
The intended implementation for Project 034 is a **28-day recurring interval** for this bounded demo (deterministic day offsets; no calendar-month clamping ambiguity). UI copy in `tools/gen_perimeter.py` and Project 034 handoff wording were corrected to “28-day interval / 28-day-cycle occurrences”. The recurrence calculation (`+28`, `+56` days), resource checks, tests and financial assumptions are unchanged. Screenshots for `/examples/pest-control/scheduling/` were recaptured after the wording correction.

## Scope
Bounded correction only: no redesign of Project 034, no changes to its WebGL lab, pest library, environment explorer, estimator, calculator or Project 035 work. No dependency added.

## Evidence
- `tools/gen_perimeter.py` occurrence helper: `addDays(spec.date,28)`, `addDays(spec.date,56)`
- Corrected labels in generated `/examples/pest-control/scheduling/` and handoff.
- Existing interaction artifact `artifacts/omega-x34-interactions.json` remains valid (behavior unchanged; dates verified).
