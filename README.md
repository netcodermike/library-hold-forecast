# Library Hold Forecast

Simulate when holds become available as library copies return and recirculate.

![Sample run from Library Hold Forecast](docs/demo.webp)

## Run

Install Python 3.11 or newer. Run these commands from the repository root.

```sh
python app.py sample.json
```

Replace `sample.json` with a JSON file following the same structure. The app prints a JSON report to standard output.

Return dates are nonnegative day offsets. Holds are ordered and each borrow occupies one copy for the configured loan period.

## Verify

Run `python check.py` with Python 3.11 or newer after the build step when applicable. The check verifies the bundled scenario and confirms that an invalid input returns an error.

## Report field `nextAvailableDay`

Forecasts the earliest pickup day for a new hold after the entire queue is assigned. Input files can use UTF-8 with or without a byte order mark.
