# Pāṇini consolidated research-to-engine audit
**Date:** 26 December 2026 | **Research:** E3-3983-D1061 | **Engine:** v0.30.0 (feature/sanskrit-engine, d16ab03cd43efc7395c4d4afb0d0dceadaba53ce)

## Decision
Do not repeat initial sūtra extraction or ID mapping. All 3,983 identifiers match across the research master, pinned engine text and engine coverage table. E3 denotes local commentary examination and a provisional analytical record, not certified interpretation or an executable derivation. All 3,983 E3 rows contain original text, padaccheda, anvaya, commentary/source, conditions, operation, formalization, computational principle and dependencies. 1,061 have additional deeper records; 2,922 have no separate deeper record. This is not a second missing corpus. Start work from the specific implementation gaps and preserve the existing evidence.

## Evidence and independently executed checks
- Latest cumulative checkpoint archive: `panini-E3-3983-D1061-increment-only.zip`; its 230 member files are preserved in the adjacent source snapshot directory. It contains the wider supporting corpus, source registry, dossiers, dependency candidates, reports, detailed JSON and graph. Read the original archive for complete supporting evidence. Three sampled archive CRC checks passed.
- Earlier sampled checkpoints E3-3781 (72 deeper records) and E3-3983 (725): all previous deeper records exist identically in D1061. The 116 archived ZIPs (about 2.93 GB total) are indexed by original filename, creation date and size (private Library identifiers omitted from the public index); other historical archives were not individually unpacked or merged. Latest cumulative snapshot is the working base, not a deletion or replacement of prior checkpoints.
- Engine source/test files retrieved at pinned commit. Actual catalogue command reproduced 3,983 total, 1,944 native, 2,088 reference, 49 overlap, 2,039 reference-only, 0 unmapped. Local unittest run: 205 discovered, 194 passed, 11 skipped, no failures. Skips require optional pinned Python Vidyut, tagged Rust, current Rust and JVM PaniniVM interfaces. The prior repository report records 205 passing with those configured; this run does not independently replay those backends.
- 3,502 research/pinned-engine text pairs are literally identical; 1 more matches after NFC and removal of whitespace; 480 still differ. These are comparison flags, not verified errors. 138 have existing engine variant/collation notes indexed by ID (which may or may not resolve this exact pair); 342 have no such non-exact/reason note found in scanned engine tables. Never automatically replace either witness.

## Native execution gap
| Chapter | Sūtras | Native bounded | Reference-only | Deeper in reference-only |
|---|---:|---:|---:|---:|
| 1 | 351 | 212 | 139 | 31 |
| 2 | 268 | 181 | 87 | 54 |
| 3 | 631 | 263 | 368 | 78 |
| 4 | 635 | 300 | 335 | 70 |
| 5 | 555 | 245 | 310 | 45 |
| 6 | 736 | 426 | 310 | 65 |
| 7 | 438 | 113 | 325 | 90 |
| 8 | 369 | 204 | 165 | 53 |
| Total | 3983 | 1944 | 2039 | 486 |

1,895 native-only plus 49 dual-mapped = 1,944 native bounded. 2,039 reference-only plus 49 dual-mapped = 2,088 reference. The reference-only queue contains 486 deeper-backed (430 exact text, 56 differing text), 1,553 other E3-backed (1,417 exact, 1 NFC/layout only, 135 differing). All have local research and reference witnesses already. Priority ordering is a recommendation, not authorization to implement or change source readings. Number of missing native handler IDs is not a measure of remaining total grammatical contexts. The 1,944 native handlers are bounded and need compositional testing.

## Action ledger
| ID | Actual remaining work | Reuse already saved | Acceptance evidence |
|---|---|---|---|
| P0 | Text identity reconciliation: 480 text pairs; 191 reference-only and 289 native-bearing | Both original texts, existing variant notes, commentary locators, source registry | Compare exact saved witness readings and distinguish spacing/spelling/ellipsis/real reading/numbering; log decision; leave unresolved rows flagged; do not fetch sources unless evidence is specifically insufficient |
| P1 | Native handler support for 2,039 reference-only IDs | E3 fields + reference witness, prioritize 430 deeper-backed exact-text IDs then 56 deeper-backed text differences after P0 | Per-ID typed condition/operation, positive and negative evidence-backed tests; separate trace witness from native operation; no fake generic handlers |
| P2 | Compose native proposals into general derivations | Existing scheduler, 11 declarative definitions, explicit scope bindings, 1,072 contextual proposal operations, affix and accent handlers | Automatic scoped eligibility, typed input facts, ordered rewrite, verified branching, rule-relative visibility, deterministic conflict handling and full trace on representative end-to-end derivations |
| P3 | Domain expansion beyond bounded cases | Existing nominal/verbal, kāraka, sandhi, accent and lexical modules and source examples | Broader stem classes, roots, lakāras, voices, compounds, kṛt/taddhita, consonant/visarga junctions, Vedic variants; independently derived positive and rejecting cases |
| P4 | Replay and regression | Existing 2,088 reference witnesses (828 Python, 834 tagged Rust, 273 current Rust, 104 PaniniVM reference-only +49 overlap), pinned tools and fixtures | Reconfigure optional four backends; reproduce skipped tests; compare native traces with existing witnesses; regression/performance before optimization |
| P5 | Source/corpus integration | Saved primary texts, E3 records, dependency candidates and versioned engine corpus | Versioned source-to-rule identity and provenance; verify standalone v3.1 schema/migrations; keep candidate dependencies distinct from proven precedence; complete scholarly audit only where explicitly required |
| P6 | R1–R4 baseline integrity | Existing historical archives, architecture/notes | Locate original standalone R1–R4 artifacts and verify bytes; D1061 reports they were not located as standalone files. Do not rewrite baselines or claim they are missing from every archive. |

No complete scholarly audit was marked in the original research ledger. Avoid blanket re-analysis of the 2,922 E3 records without separate deeper JSON. Resolve a deeper issue only if implementation or validation exposes a specific evidence gap. No new research, code change, push, or scheduler restart performed.

## Deliverables
- CONSOLIDATED_SUTRA_ENGINE_LEDGER.csv: all research fields plus engine mapping, handler, reference witness, original/pinned text, alignment flag, deeper coverage, provenance and next action.
- NATIVE_PENDING_2039.csv: exact native implementation queue, deeper-backed records first.
- TEXT_ALIGNMENT_QUEUE_480.csv: exact flagged reading pairs, including existing notes; not a scholarly ruling.
- NATIVE_BOUNDED_1944.csv: do not remap; integrate/expand only as necessary.
- CHAPTER_RECONCILIATION.csv and RECONCILIATION_SUMMARY.json: counts, cross-checks, prior snapshot evidence.
- CHECKPOINT_INDEX.json: all 116 discovered archived ZIPs by name/date/size; private identifiers omitted.
- ENGINE_TESTS.log: actual local verbose test results. Other copied engine/research ledgers and latest complete checkpoint source files preserve provenance.
- build_consolidation.py: reconciliation logic used in this workspace.

Sources: Library /Research/Panini_Computational_Research; engine commit https://github.com/JayaKumarPommala/khagola-panini/commit/d16ab03cd43efc7395c4d4afb0d0dceadaba53ce ; engine docs at that commit, not stale earlier chats.
