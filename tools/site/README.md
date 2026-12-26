# Static research atlas

The generated site lives in `docs/`. It reads the frozen consolidated corpus and audit snapshot, not a newly researched corpus.

Rebuild with Python 3: `python tools/site/build_data.py`.
Preview: `python -m http.server 8000 --directory docs`.
GitHub Pages source: branch `research/consolidated-baseline`, folder `/docs` (repository Settings → Pages).
The 32 pāda shards preserve the full ledger and joined deeper records. The search index includes rule identifiers, Sanskrit, classification, engine status and operation. No server or scheduler is required.

The current implementation overlay lives in `docs/data/implementation-current.json`; the generated research shards remain the frozen baseline. The website joins the overlay to current engine status. Update the overlay and archived run ledgers together when a new engine batch is verified.
