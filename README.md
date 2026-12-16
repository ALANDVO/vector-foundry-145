# vector-foundry-145 — Alan Vo

Current version: `1.1.0`.

> Work in progress. This checkpoint may be incomplete or fail tests. See PLAN.md and STATUS.md before use.


An AI skill that provides design intelligence for building professional UI/UX across multiple platforms.

## Contact
- **Author:** Alan Vo
- **Website:** https://alanvo.net
- **X:** https://x.com/alanvoasi

## Features (WIP)

### [0.1.0] - 2026-12-12
- Fixed `--global` CLI option parsing bug (issue #215)
- `uipro init --ai claude --global` now works without `error: unknown option '--global'`

### Planned
- AI type validation (issue #528: valid types: claude, cursor, windsurf, antigravity, copilot, roocode, kiro, codex, qoder, gemini, trae, opencode, continue, codebuddy, droid, kilocode, warp, augment, codewhale, universal, all)
- Gallery data sync (issue #573 B: add gallery/ to sync-assets CI)
- Gallery subtitle fix (issue #573 C.1: "from Antigravity Kit" → "from UI/UX Pro Max")
- StyleCard keyboard accessibility (issue #573 D.1)
- ...

## Usage

```bash
# Initialize a project for a specific AI platform
uipro init --ai claude

# Initialize with global install
uipro init --ai claude --global

# Initialize for all platforms
uipro init --ai all
```

## Development

See `PLAN.md` for the roadmap and `CHANGELOG.md` for release history.

Maintainer: Alan Vo <alanvo@gmail.com>
