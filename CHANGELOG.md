# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Auto-detect comma vs tab delimiters in the trade importer so `.tsv` exports can be loaded directly.

## [0.1.0] - 2026-06-22

### Added
- Initial MVP release of OpenQuantKit.
- `Trade` data model.
- CSV importer and exporter.
- Risk calculator (risk per trade, R-multiple).
- Performance metrics: total trades, wins, losses, win rate, average win,
  average loss, profit factor, expectancy, net R, max drawdown, max losing streak.
- Simple backtest result summary.
- Command-line interface (`openquantkit`) built with Typer.
- Example CSV and basic usage script.
- Test suite with pytest.

[Unreleased]: https://github.com/Therealmaxm/openquantkit/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/Therealmaxm/openquantkit/releases/tag/v0.1.0
