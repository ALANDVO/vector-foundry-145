# Changelog

## 1.3.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.2.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.1.1 — work-in-progress checkpoint

### Added
- New `version` CLI subcommand with `--format` flag (text/json output)
- `--version` displays version, author, website, and X profile

## 1.1.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.0.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

# CHANGELOG

## [0.1.0] - 2026-12-12
### Added
- Fixed `--global` CLI option parsing bug (issue #215)
- `uipro init --ai claude --global` now works without `error: unknown option '--global'`

### Changed
- CLI now recognizes `--global` flag for `init` subcommand
- Flag stored as `is_global` attribute

### Fixed
- Resolved `AttributeError: 'Namespace' object has no attribute 'global_flag'`
- Used `dest="is_global"` in argparse to avoid Python keyword conflict

---

Alan Vo · [alanvo.net](https://alanvo.net) · [X: @alanvoasi](https://x.com/alanvoasi)
