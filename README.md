
This tool dynamically allocates a total discount amount (kitty) among sales agents based on weighted, normalized performance metrics.

## Features
- Fair, configurable allocation logic
- Modular, readable code
- Justifications for each allocation
- Configurable via JSON
- Bonus: Markdown report generator

## Run Instructions
```bash
python main.py
```

## Input Example
See `sample_input.json`

## Output
- Allocations in `sample_output.json`
- (Optional) Report in `output/report.md`

## Test
```bash
python -m unittest test_engine.py
```