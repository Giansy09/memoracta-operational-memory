# Evaluation kit

This is a human-run, qualitative paper exercise using the wholly synthetic fixtures in `../examples/`. It requires no application or AI system.

Read [scenarios](evaluation-scenarios.md) and apply the [checklist](evaluation-checklist.md). Then compare your reasoning with `../examples/expected-evaluation-results.json`.

The answer key is authored and illustrative. The number of cases is too small and unblinded to support performance claims. Do not describe it as a benchmark, production validation, or evaluation of AI.

## Regression checks

`reference_rules.py` contains only the small as-of and precondition-presence rules exercised by this paper kit; it is not product code and does not determine whether cited evidence semantically proves a claim. From the repository root, run the regression tests with bytecode generation disabled:

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
python -m unittest discover -s evaluation-kit -p "test_*.py" -v
```

These tests check cutoff boundaries, cited evidence availability, and the missing maintenance-approval case in these fixtures only; they are not product or AI validation.
