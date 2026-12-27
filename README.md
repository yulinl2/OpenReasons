# OpenReasons

> New session, no instructions? Start at MetaProof `ledgers/ROOT-SEED.md` ( https://github.com/yulinl2/MetaProof/blob/main/ledgers/ROOT-SEED.md ), first screen, then this file (the owner, 2026-10-04; MetaProof #263).

> *Open-source your ideas, not just your code.*

**2026-10-16 owner scope:** OpenReasons is primarily a **claim/document decomposer and
source-linked formal encoding instrument**, historically named OpenPriors. The separate
[OpenPriors research programme](https://github.com/yulinl2/OpenPriors) studies novelty,
provenance and reconstructability. Downstream structure matching, analogy and `1−coverage`
are experimental tools, not a definition of novelty or a completed scientific research loop.
See the [owner-scope correction](https://github.com/yulinl2/OpenPriors/blob/3d1fd17671b0491109d7be5af6d083616d1e58ca/README.md)
and the [earlier instrument correction](https://github.com/yulinl2/OpenReasons/blob/bcf61f8aeba82097f993314b6365202ce9cc4efa/README.md).

The historical pipeline represents encoded claims as (object, attribute, relation) graphs,
matches structure, proposes candidate analogies and stores judgments. Source-substring
grounding and CI check declared invariants; they do not establish mathematical truth,
semantic completeness, causal descent or scientific novelty.

## 🎈 See it, don't read it

**[▶ Open the interactive dashboard](https://demo.open-priors.org/)** — a single
self-contained page ([`docs/index.html`](docs/index.html)) with **four zoom levels**, from a
10-year-old's story to the raw audit graph:

| 🎈 Story | 🗺️ The Map | 💡 Candidate comparisons | 🔧 Under the Hood |
|---|---|---|---|
| what it does, in emoji | the 4 fields + the analogy web | the guesses, verdicts, experiment | the graph, a fact unpacked, the schema |

It reads live from the pipeline's own output (`make demo` rebuilds it), so it never drifts from
what the pipeline reports. *(If the Pages link isn't live yet, open `docs/index.html`
directly — it needs no server and no network.)*

Prefer prose? **[📄 Read the audit report](REPORT.md)** — a consolidated, technical write-up of
every literature, lineage, analogy, discovered role, conjecture, research direction, and all
four numerical experiments, with **every figure computed live** from the pipeline (`make report`
rebuilds it; CI fails if it's stale).

## The pipeline

```
 raw document ─▶ decompose ─▶ ground ─▶ retrieve/novelty ─▶ lineage
   (A)            (A·B·C)       (D)         (E·F·K)           (L)
                                                                │
            ┌───────────────────────────────────────────────────┘
            ▼
   unified (object, attribute, relation) graph ─▶ cross-domain analogy ─▶ conjecture ─▶ evaluate ─▶ query
              (M)                                    (N·O)                    (P)          (Q)        (S)
                                          └────────── one command: make pipeline (R) ──────────┘
```

**Front end (A–C)** turns raw text into structure; **middle (D–L)** turns structure into a
structural-coverage and candidate-lineage signal; **graph layer (M–S)** unifies it all into one queryable graph
that proposes analogies *across encoded literatures* and records judgments.

| Epic | Dir | What it does |
|---|---|---|
| **A** | [`decomposer/`](decomposer) | First-principles document decomposition: raw LaTeX/HTML/Markdown → clean **nested hierarchical** tree + node/edge graph (de-redundancy, data-class classification, cross-ref resolution). Verified by char-coverage conservation, schema, reference integrity, idempotence, **differential oracle vs LaTeXML HTML (0.85 recall)**. |
| **B** | [`concept_graph/`](concept_graph) | Lifts structure into the **(object, attribute, relation)** representation + a reasoning DAG + SME bridge. |
| **C** | [`matcher/`](matcher), [`analogy/`](analogy) | MAC content-vector retrieval + linchpin **renaming-invariance**; SME structural alignment + candidate-inference **novelty detector** (recovers the textbook solar→atom mapping). |
| **D** | [`grounding/`](grounding) | Prose→dgroup **grounding gate** (every symbol a verbatim source substring); solves 4 riddles; Banach/discrimination cases on real math. |
| **E–G** | [`retrieval/`](retrieval), `analogy/` | Library-scale **MAC/FAC** nearest-prior retrieval; full-proof **set-cover** decomposition (novel residual); deeper SME (minimal ascension, skolem penalty). |
| **H–J** | `decomposer/`, `analogy/`, `retrieval/` | HTML-native ingestion + cross-path differential; trickle-down systematicity; **SimHash-LSH ANN** for MAC at scale (<1% examined). |
| **K–L** | `retrieval/`, `grounding/` | Real paper end-to-end (**arXiv 2006.06138** → residual COUNTERFACTUAL+NESTED); multi-result **reasoning lineage** DAG. |
| **M** | [`graph/`](graph) | The end-goal package: one unified graph — entity/fact/functor/result nodes, **reified facts** (n-ary + nested CAUSE, lossless), JSONL persistence; questions become traversals. |
| **N–O** | `graph/` | **Cross-domain analogy** edges (a second literature); the role ascension is **discovered unsupervised** from CAUSE structure across a third literature → *weighted-conformal ~~ Banach ~~ VC-generalization*. |
| **P–Q** | `graph/` | **Analogical conjecture transfer** ("the conformal procedure has a fixed point"); an in-session sub-agent **judges** each conjecture, gated deterministically. |
| **R–S** | `graph/` | **Capstone driver** (the whole chain as one command + one graph) and a **query DSL** (path / shared-ancestor / explain-analogy / conjecture lookup). |
| **U** | `graph/` | A **fourth literature** (martingale concentration) joins the analogy web with **no new design** — its bounded-difference martingale is auto-discovered to play the same structural-property role → *…:: bounded-martingale : concentration*. |
| **AC** | `graph/` | A **fifth literature** (online learning / regret) joins the same way — its **no-regret play** is auto-discovered at the identical `PC/2` structural-property role → *…:: no-regret play : sublinear regret*. Five fields, one mechanism, zero engine changes. |
| **AI** | `graph/` | A **third real paper linked as candidate evidence**: C6 (historically judged plausible) motivated the **Gibbs–Candès Adaptive Conformal Inference** ingestion; its online coverage-level update is not the original batch weighting procedure. It decomposes as a **cross-field synthesis** (online + conformal priors), its novel residual is the online α-update rule and the `NO_REGRET→COVERAGE` bridge (not predicted: C6's projection has no `COVERAGE` relation), and it sits at the analogy junction of both fields. Related structural evidence retained; exact confirmation remains unresolved. |

## Run the whole thing

```bash
make setup        # one venv, pinned deps
make pipeline     # the capstone: ingest 5 literatures -> analogies -> conjectures -> verdicts
make query        # interrogate the unified graph
make test         # all configured unit and integration tests
```

The front-end stages (decompose → ground) run via `make run`; each package's README has its
own runnable demos and `PYTHONPATH` one-liners.

## How it's built (governance)

See [`ROADMAP.md`](ROADMAP.md): epic → iteration → step hierarchy, branch strategy, CI as
the supervision gate (10 workflows), and the backup/redundancy policy (push-after-iteration;
triple JSON/JSONL representations; provenance + content hashes; pinned deps + emitted JSON
Schema; reproducible outputs via `SOURCE_DATE_EPOCH`). Each epic's `docs/` holds its
lit-review (sub-agent produced), ADRs, and development log.

## Fixture validation (not a novelty benchmark)

The pipeline is exercised end-to-end on raw text, and the novelty signal is validated with
positive **and** negative controls that together span the lexical < structural distinction:

| Demonstration | What it shows | Result |
|---|---|---|
| **Riddles** (`grounding.cli`) | *identical surface, different structure* → different answer | riddles 1&2 → "1 hour" (`DIVIDES`); 3&4 → "3 hours" (`EQUALS`) |
| **Banach case** (`grounding.casestudy`) | *different surface, same structure* → an instance | problem_07 Q1 vs Banach: novelty **0.09**, "INSTANCE — known machinery, relabeled"; isolates `ITERATION_COMPLEXITY` as the lone novel fact |
| **Discrimination** (`grounding.discrimination`) | the detector is *not vacuous* | Banach vs Q1 = 0.09 (instance) **vs** Banach vs Q2 = 1.00 (distinct theorem); margin **0.91** |

These authored comparison cases show that the implemented structural score distinguishes
the supplied encodings. The reported 0.91 score gap is not a scientific-novelty accuracy
estimate and cannot establish general semantic recognition.

## Historical extensions (breadth & depth)

The historical implementation extends the comparison interface from pairs to a library and encoded proofs:

| Stage | What it adds | Result |
|---|---|---|
| **retrieval / MAC·FAC** (`retrieval.cli`) | *breadth*: retrieve the **nearest known prior** from a theorem library (cheap content-vector MAC filter → SME/FAC rerank) | Q1 → INSTANCE of Banach (0.09); Q2 → largely-novel extension of the CLT skeleton (0.70); distractor never selected |
| **proof decomposition** (`retrieval.decompose`) | *depth*: explain a **full proof as a composition** of known theorems (greedy set-cover, MDL) | Q1 proof = Banach + strong-convexity + Kantorovich–Rubinstein, with the ε-sensitivity assumption + iteration bound as the **novel residual** |
| **deeper SME** (`analogy.align`) | *depth*: **minimal ascension** (near-synonym predicates align via a type lattice) + **skolem-penalized** inferences (opt-in) | `MINIMIZE`≈`OPTIMIZE` now align; defaults unchanged |

The historical suite tests implementation invariants; test count is not independent research evidence.

## Historical graph-layer demonstration

The graph layer (M–U) runs a demonstration on encoded mathematical results from several fields. `make pipeline` prints it in one pass:

| Stage | What it does | Result |
|---|---|---|
| **unify** (`graphstore.pipeline`) | one (object, attribute, relation) graph, reified facts | Generated report records 215 nodes / 517 edges; encoded facts retain their representation |
| **lineage** | propose candidate structural lineage links | `split → weighted → counterfactual` conformal; analogous chains in optimization, learning & concentration |
| **analogy** (`crossdomain`, `multidomain`) | discover cross-domain analogies, **roles read from CAUSE structure, unsupervised** | *weighted-exchangeability : coverage :: contraction : convergence :: uniform-convergence : generalization :: bounded-martingale : concentration* — role inferred from the supplied CAUSE encodings; not independent semantic discovery |
| **transfer** (`transfer`) | project candidate inferences as conjectures | *"by analogy with Banach, the conformal procedure has a **fixed point**"* (an invented object) |
| **evaluate** (`evaluate`) | an in-session sub-agent judges each conjecture; a deterministic gate checks the recorded verdict and grounding | fixed-point conjecture **plausible** (recovers conformal self-consistency); a capacity conjecture **implausible** (conformal is distribution-free) |
| **investigate** (`discover`) | project reviewed current scope from the preserved historical direction artifact | historical C2/C4/C5/C7 plans are archived; successor questions unresolved; no active research launch |
| **historical controls** (`make historical-controls`) | Explicit reproducibility/regression command (not current research dispatch) | C2: restricted weighting sweep and counterexample to identification by χ² alone; C4: known Gaussian-mixture EM bound reproduced on a finite grid; C5 and C7: closed-form recurrence checks. None independently validates scientific generator discovery. |
| **query** (`dsl`) | interrogate the graph | one path runs from a conformal theorem through the analogy web into a learning-theory result |

The pipeline runs end to end, but candidate judgments and small numerical controls are not
independent validation. The prediction ledger retains seven historical conjectures and
zero exact structural confirmations; the candidate C6 paper changes the original target.
See [REPORT.md](REPORT.md#8-prediction-ledger--structural-evidence-and-unresolved-claims)
for the exact gate and its limits.

## Frontier

The [2026-10-16 decomposer-role audit](https://github.com/yulinl2/OpenPriors/blob/3d1fd17671b0491109d7be5af6d083616d1e58ca/research/DECOMPOSER-ROLE.md)
records the September 28 observation: 0 `assert` nodes among 299 nodes in six Markdown
documents. This is a historical recall-gap witness, not a fresh measurement on current main.
The immediate question is whether a decomposer can recover source-faithful **semantic claims**,
including their binding, scope and premises, rather than document structure alone. Test on
unseen source documents with independently annotated claims and held-out inference demands;
report omissions, contradictions, grounding coverage, semantic fidelity and total retrieval,
construction and verification costs. Distinguish tool regression tests, known-result
reproduction and genuine held-out experimental evidence. The broader OpenPriors novelty
estimand and real scientific prediction remain open; scaling the historical graph does not
resolve these issues.

The default `make experiment` command now reads the reviewed current research scope and launches nothing. Use `python -m graphstore.discover --historical` only to inspect the original archived next steps; `make historical-controls` explicitly replays the older numerical controls. All current readers use `graphstore.discover.current_projection` and fail closed when the pinned historical/evidence payload changes.
