# Contributing to OpenQuantKit

First off — thank you for taking the time to contribute! 🙏 OpenQuantKit is a
community-driven, educational toolkit, and contributions of all sizes are
welcome: bug reports, documentation fixes, new metrics, examples, and features.

## Code of Conduct

This project and everyone participating in it is governed by our
[Code of Conduct](CODE_OF_CONDUCT.md). By participating, you are expected to
uphold it. Please report unacceptable behavior via a private GitHub issue or
the contact in [SECURITY.md](SECURITY.md).

## Ways to Contribute

- 🐛 **Report bugs** — open an issue using the Bug Report template.
- 💡 **Suggest features** — use the Feature Request template.
- 📖 **Improve docs** — typos, clarity, and examples are all valuable.
- 🧪 **Add tests** — coverage for edge cases (empty data, all-losses, etc.).
- ⭐ **Good first issues** — look for the `good first issue` label.

## Development Setup

```bash
# 1. Fork and clone
git clone https://github.com/<your-username>/openquantkit.git
cd openquantkit

# 2. Create a virtual environment
python3 -m venv .venv
source .venv/bin/activate   # macOS / Linux

# 3. Install in editable mode with dev tools
pip install -e ".[dev]"

# 4. Run the tests
pytest

# 5. Lint and format
ruff check .
ruff format .
```

## Pull Request Process

1. Create a branch from `main`: `git checkout -b feature/short-description`
2. Make focused, atomic commits with clear messages.
3. Add or update **tests** for any behavior change.
4. Ensure `pytest` passes and `ruff check .` is clean.
5. Update `CHANGELOG.md` under the `[Unreleased]` section.
6. Open a PR using the provided template and link any related issue.

## Commit Message Style

Use clear, present-tense messages. We loosely follow
[Conventional Commits](https://www.conventionalcommits.org/):

```
feat: add max losing streak metric
fix: handle empty trade list in profit factor
docs: clarify CSV date format
test: cover all-winning-trades edge case
```

## Coding Standards

- Python 3.11+, formatted with `ruff format`.
- Keep functions small and pure where possible — metrics should be easy to test.
- Every public function gets a docstring explaining the formula or behavior.
- No silent failures: validate inputs and raise clear errors.

## Questions?

Open a [discussion or issue](https://github.com/Therealmaxm/openquantkit/issues).
We're happy to help you land your first contribution.
