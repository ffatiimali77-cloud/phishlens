# 06. CLI reference
| Command | Purpose |
|---|---|
| `python -m phishlens analyze --input FILE --out report/` | .eml, .csv (needs a `body` column) or text file |
| `python -m phishlens analyze --input - --out report/` | pasted or piped text |
| `python -m phishlens train` | train the model |
| `python -m phishlens evaluate --split val` or `test` | compare the methods |

To paste: run the `--input -` command, paste, then press Ctrl+Z and Enter (Windows) or Ctrl+D (Linux/macOS).

Output: `results.json` and `results.csv`. Exit code 0 on success, 1 on an input error, 2 on wrong arguments.
