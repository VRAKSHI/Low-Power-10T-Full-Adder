# Contributing

Thanks for improving this project. Contributions should strengthen reproducibility and preserve the scientific record.

## Before submitting

1. Run `python scripts/validate_repo.py`.
2. Verify every schematic or waveform is legible and maps to a named experiment.
3. State process, PDK, voltage, corner, temperature, transistor size, stimulus, and measurement interval.
4. Do not add proprietary PDK data, license server configuration, credentials, or other restricted files.
5. Distinguish original measurements from inferred or calculated values.

## Pull requests

- Keep changes focused.
- Update the README or relevant document when repository structure or results change.
- Name image files descriptively: lower-case, hyphen-separated names are preferred.
- For numerical results, update both the report or image evidence and `results/summary.csv`.

## Reporting issues

Use the GitHub issue templates for bugs or documentation gaps. When reporting a simulation difference, include simulator version, PDK version, testbench, supply voltage, corner, and the smallest configuration that reproduces the issue.
