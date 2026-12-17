# Reproduction Guide

## Reported environment

- Cadence Virtuoso
- ADE L
- 45 nm CMOS process
- 2 V nominal supply for the base configuration
- 1 V supply for voltage-scaled configurations
- TT base process corner
- SF process-corner experiment
- 45 nm base channel length and 90 nm experimental channel length

## Minimum reproducibility package

For independent verification, contribute or retain:

1. A Cadence-readable schematic and symbol.
2. A SPICE/HSPICE netlist exported from the final topology.
3. An ADE L setup or `.scs` state file.
4. PDK name and exact version.
5. Testbench stimulus for A, B, and Cin.
6. Supply voltage and process-corner definitions.
7. Temperature and transistor sizing.
8. Start/end time and average-power measurement configuration.
9. Raw simulation output and full-resolution waveforms.
10. A short checksum manifest for generated artifacts.

## Suggested testbench

Apply all eight input combinations from the truth table, with sufficient settling time before and after each transition. Record Sum and Cout and measure average supply current over an identical window for every configuration.

Do not use the waveform screenshots alone as raw simulation evidence. Export the transient data so it can be checked, plotted, and statistically analyzed.

## Verification checklist

- [ ] Sum and Carry satisfy the truth table.
- [ ] No undefined or high-impedance transitions remain at the outputs.
- [ ] All input combinations are exercised.
- [ ] Supply current is averaged over the same window.
- [ ] PVT labels match the PDK setup.
- [ ] Power values use `Pavg = VDD × Iavg`.
- [ ] The machine-readable summary matches report figures.
