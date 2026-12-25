# Growth Operating System v1.1.0

This release adds a thirteenth module, `search-content-writer`, and corrects advice in `ai-search-visibility`.

## Added

- `search-content-writer`: writes, rewrites and audits a single web page for any brand, using a private brand profile.
- A draft checker, `check_draft.py`, that runs locally with no dependencies, plus unit tests.
- [Documentation](docs/search-content-writer/README.md) with architecture, process and claim-handling diagrams, and a [methodology](docs/search-content-writer/METHODOLOGY.md) that rates the evidence behind each rule.
- `bundles/search-content-writer.skill` for direct upload.
- `.gitignore`, which keeps `brand-profile.md` files out of the repo.

## How it fits

`content-engine` plans what to publish. `search-content-writer` produces the page and hands over to `structured-data-engine`, `authority-engine`, `conversion-cro` or `growth-intelligence`.

## Changed

- `ai-search-visibility`: updated to match Google's December 2026 guidance and 2026 citation research. It now treats llms.txt as optional, describes statistics as a moderate factor, and advises against filler FAQs. Sources are listed in the [evidence file](plugins/growth-os/skills/search-content-writer/references/evidence.md).

## Unchanged

The other 11 modules are the same as in v1.0.0.
