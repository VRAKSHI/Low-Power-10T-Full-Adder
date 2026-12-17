# Experimental Results

## Measurement convention

Average power is derived from supply voltage and average supply current:

```text
Pavg = VDD × Iavg
```

The reduction ratio is calculated from the base and combined powers:

```text
reduction = (Pbase - Poptimized) / Pbase × 100
           = (29.58 - 7.099) / 29.58 × 100
           ≈ 76.0%
```

## Recorded results

| Scenario | VDD | Corner | Channel length | Average current | Average power |
|---|---:|---|---:|---:|---:|
| Base | 2 V | TT | 45 nm | 14.79 µA | 29.58 µW |
| Voltage scaling | 1 V | TT | 45 nm | 4.5945 µA | 4.5945 µW |
| Process corner | 2 V | SF | 45 nm | 13.07 µA | 26.14 µW |
| Channel length | 2 V | TT | 90 nm | Not reported | Not reported |
| Combined | 1 V | SF | 90 nm | Not reported | 7.099 µW |

The combined row uses the value displayed in `results/final_optimized_power.png`. The report does not provide a separate combined average-current value.

## Interpretive caveats

- The repository contains result captures, but not the original Cadence `.scs`, `.cir`, ADE state, or PDK.
- The base and optimized images must be compared only if they use the same input stimulus, temperature, and measurement window.
- `TT` and `SF` identify process corners as reported in the project, but complete PDK and Monte Carlo setup details are not included.
- Process variation, voltage scaling, and length scaling are not independent enough to claim causal isolation without the missing testbench and raw waveform data.
- The 76% reduction is a report-level comparison for the displayed base and combined configurations, not a PVT-normalized guarantee.
