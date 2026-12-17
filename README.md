# Low-Power 10T Full Adder

![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Python validation](https://img.shields.io/badge/validation-Python-blue.svg)

A Cadence Virtuoso case study on leakage-aware design and power reduction for a 1-bit 10-transistor CMOS full adder in a 45 nm CMOS process.

## Highlights

- 1-bit full adder with Sum and Carry outputs
- Base 10T topology and implemented topology schematics
- Cadence ADE L transient waveforms
- Supply-voltage, process-corner, and channel-length optimization study
- Reported average-power reduction from 29.58 µW to 7.099 µW
- Machine-readable result summary and repository validation

## Repository Map

| Path | Description |
|---|---|
| [`schematics/`](schematics/) | Base and implemented circuit schematics |
| [`simulations/`](simulations/) | Transient-simulation waveform captures |
| [`results/`](results/) | Power-measurement captures and machine-readable summary |
| [`report/`](report/) | Mini-project report |
| [`docs/`](docs/) | Reproduction and experimental-design notes |
| [`scripts/`](scripts/) | Repository validation utilities |

## Circuit and Simulation

The implementation uses inverter-based CMOS logic. The exact transistor netlist and Cadence library configuration are not present in this repository; both schematics are therefore the authoritative visual source of the implemented topology.

### Base paper circuit

![Base 10T full adder](schematics/base_10T_full_adder.png)

### Implemented circuit

![Implemented 10T full adder](schematics/implemented_10T_full_adder.png)

### Base waveform

![Base design waveform](simulations/base_10T_full_adder_waveform.png)

### Implemented waveform

![Implemented design waveform](simulations/implemented_10T_full_adder_waveform.png)

## Truth Table

| A | B | Cin | Sum | Cout |
|---|---|-----|-----|------|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 | 1 |

See [`docs/RESULTS.md`](docs/RESULTS.md) for the formulas and detailed interpretation.

## Optimization Study

| Technique | Configuration investigated |
|---|---|
| Supply-voltage scaling | 2 V to 1 V |
| Process variation | TT to SF model-library corner |
| Channel-length scaling | 45 nm to 90 nm |
| Combined optimization | Voltage scaling, process corner, and channel length applied together |

These steps are reported in the project report and should be reproduced only with the same process PDK, circuit topology, stimulus pattern, and measurement interval.

## Results

The base measurement was 14.79 µA at 2 V, giving:

`P = VDD × Iavg = 2 V × 14.79 µA = 29.58 µW`

The combined optimized configuration reports 7.099 µW. Therefore:

`(29.58 - 7.099) / 29.58 × 100 ≈ 76.0%`

| Configuration | VDD | Average current | Average power |
|---|---:|---:|---:|
| Base | 2 V | 14.790 µA | 29.580 µW |
| Supply scaled | 1 V | 4.5945 µA | 4.5945 µW |
| SF process corner | 2 V | 13.070 µA | 26.140 µW |
| Channel length changed | 2 V | Not reported | Not reported |
| Combined optimization | 1 V | Not reported | 7.099 µW |

Use the evidence image and report as the primary citations, and the CSV for machine-readable organization.

### Base power

![Base power result](results/base_paper_power.png)

### Optimized power

![Optimized power result](results/final_optimized_power.png)

## Report and Reproducibility

- [Complete project report](report/10T_Full_Adder_Project_Report.pdf)
- [Reproduction guide](docs/REPRODUCTION.md)
- [Experimental results and limitations](docs/RESULTS.md)
- [Machine-readable results](results/summary.csv)

For a Cadence workflow, add the exported `.sch`, `.cir`/`.net`, ADE state, PDK/technology-version details, testbench stimulus, and simulation script to the corresponding folders before publishing a fully reproducible implementation.

## Validation

The repository validator uses only the Python standard library and Pillow for PNG checks:

```bash
python scripts/validate_repo.py
```

It checks required files, image readability, result-summary consistency, truth-table values, and local Markdown links.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Please do not commit proprietary PDK data or Cadence license-protected files.

## Citation

See [CITATION.cff](CITATION.cff). Repository files preserve the project evidence available at the time of publication.

## License

Source, documentation, and supporting assets are released under the [MIT License](LICENSE), unless a specific file states otherwise.
