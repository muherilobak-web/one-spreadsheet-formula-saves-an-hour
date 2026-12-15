[![make.fun · u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/muherilobak-web/one-spreadsheet-formula-saves-an-hour/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/muherilobak-web/one-spreadsheet-formula-saves-an-hour/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

# One Spreadsheet Formula That Saves an Hour

A single Google Sheets spill formula that cleans a whole column of messy
names at once: it trims and normalizes spaces (including non-breaking
spaces from web/CRM pastes), title-cases each word, drops blank
and space-only rows, collapses duplicates that differ only in case or
spacing, and sorts the result A-Z, with no helper column and no fill-down.
An all-blank source column yields a blank result instead of an error.

Running the program writes the entry text (formula, worked example,
when-to-use line, and error checklist) to `entry.txt` in the directory
named by `MAKEFUN_OUTPUT_DIR`, or `/output` when that is unset:

```sh
python3 main.py
```

## License

MIT, see [LICENSE](LICENSE).
