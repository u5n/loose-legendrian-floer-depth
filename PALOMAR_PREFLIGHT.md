# Palomar preflight for version 2.0.0

**Local build and proof checks passed.** This is a source snapshot for review. No registry decision, identifier or official sandbox result is claimed.

## Intake fields

| Field | Value |
|---|---|
| Repository | [u5n/loose-legendrian-floer-depth](https://github.com/u5n/loose-legendrian-floer-depth) |
| Selected project | `palomar` |
| Comparator configuration | [palomar/comparator.json](palomar/comparator.json) |
| Metadata | [palomar/formalization.yaml](palomar/formalization.yaml) |
| Author and responsible maintainer | Haozun Huang |
| Origin | Source-based, substantive development in this repository |
| Revision | Archived release `b433ba26480eb3cd307ab6fac3e23b46b152c6ee`. To include the subsequent DOI metadata, use the full SHA of the reviewed post-release commit instead. |
| Licence | [Apache-2.0](LICENSE) at the repository root. The subproject contains an identical copy for standalone use. |

The [submission policy](https://github.com/PalomarRegistry/PalomarPolicy/blob/main/CONTRIBUTING.md) was checked at file blob `c58dc7b0ab8e8f8fb10644efae07f3df9c354c79`. Sections 6.1–6.2 allow a nested selected project. All paths in the table are relative to the repository root.

## Mechanical evidence

| Item | Local result |
|---|---|
| Lean | `leanprover/lean4:v4.36.0`, compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. All four Lean sources use the module system. |
| Lake | Declarative [Lakefile](palomar/lakefile.toml), generated [manifest](palomar/lake-manifest.json), no external packages. Std ships with the toolchain. No Git dependency or Git revision is needed. |
| [Challenge](palomar/Challenge.lean) | 206 lines, 9,083 bytes, 12 deliberate theorem holes. The [informal account](palomar/README.md) covers each selected statement. |
| [Solution](palomar/Solution.lean) | 70 theorems with proofs. No holes, added axioms, unsafe declarations or `native_decide`. Exact assembly from 39 and 31 declarations checked independently of type comparison. |
| Axioms | The union over all 70 imported proof declarations is `propext`, `Quot.sound` and `Classical.choice`. Challenge is excluded from the import used for this audit. |
| Comparator | Selected 12 theorem types and their proof dependencies accepted on local exports. The other 58 names are covered by the separate Lean audit. |
| Metadata | PyYAML duplicate-key checks, cross-file checks and validation against [the upstream v0.4 schema](https://github.com/mathlib-initiative/formalization.yaml/blob/main/schema/v0.4.schema.json) passed. The category codes occur in the [arXiv](https://github.com/PalomarRegistry/PalomarSubmission/blob/main/taxonomies/arxiv-categories.json) and [MSC](https://github.com/PalomarRegistry/PalomarSubmission/blob/main/taxonomies/msc2020-codes.json) snapshots. CITATION.cff passed the [CFF 1.2.0 schema](https://github.com/citation-file-format/citation-file-format/blob/1.2.0/schema.json). The official licence detector and editorial review remain separate. |

The inspected [minimum](https://github.com/PalomarRegistry/PalomarSubmission/blob/main/toolchains.json) was v4.35.0-rc2. The inspected [Verso window](https://github.com/PalomarRegistry/PalomarSubmission/blob/main/verso-toolchains.json) contained v4.37.0, v4.37.1 and v4.38.0-rc2. Rendering on 4.36.0 is best effort. The configured version preserves the tested proof environment.

## Reproduction

Run these commands at the repository root with Lean and Lake 4.36.0 on the path. The second command takes a local copy of the linked schema with SHA-256 `25ff6b25ca4511635aff4443cf20480c15e59dddf19591c730950b442ea54fce`. Python packages for that command are PyYAML and jsonschema.

```sh
python -B verify.py --lean --paper --metadata
python -B verify.py --schema /path/to/v0.4.schema.json
cd palomar
lake build
lake comparator --config comparator.json --paranoid
```

The final command is the recommended fresh source-to-proof check on a host supporting bubblewrap. It was **not** available in its sandboxed form on this Windows host.

### Local comparison record

After the build, each module was exported with `lake env leanexport MODULE -- NAMES`. The export roots comprised the 12 configured names, the kernel primitive list in Lean 4.36.0's `Lake/CLI/Check.lean` and the three permitted axioms. The SHA-256 fingerprints of those local NDJSON exports were

```text
6ce4be60a6f623f5fdd0f8dfdefca17caf34bcdb9a04d8a7072ac5c7347c4852  Challenge-selected.ndjson
abfb05cc3741954e5bd459d2c2ba830f8c242843a2a976f1ab62e4ed821a89d1  Solution-selected.ndjson
```

Comparator used `--challenge-from-export` and `--solution-from-export` with `--paranoid` and `--inadvisably-no-sandbox`. Exit status was zero. Its warning matters. This mode trusts the export step and cannot independently establish correspondence of the export to a future public checkout. The output is reproduced here for that limited claim.

```text
WARNING: Sandbox disabled, this run is not trustworthy.
Running Lean paranoid kernel on solution
Lean paranoid kernel accepts the solution
Running lean4lean kernel on solution
checked 3808 declarations
lean4lean kernel accepts the solution
Running nanoda kernel on solution
nanoda kernel accepts the solution
Running con-leche kernel on solution
con-leche: 1 inductive blocks modelled in-process: Lean.Syntax (30 generated records, checked by the fold as declarations and not counted as records of the file)
con-leche: accepted 3807 declarations (--verified)
con-leche kernel accepts the solution
Running con-ron kernel on solution
con-ron: 1 inductive blocks modelled in-process: Lean.Syntax (30 generated records, checked by the fold as declarations and not counted as records of the file)
con-ron: accepted 3807 declarations (--verified)
con-ron kernel accepts the solution
Running Lean default kernel on solution
Lean default kernel accepts the solution
Your solution is okay!
```

## Release boundaries

The [version 2 preprint](https://doi.org/10.5281/zenodo.25534599) and its source archive correspond to [the v2.0.0 release](https://github.com/u5n/loose-legendrian-floer-depth/tree/v2.0.0). The [version 1 archive](https://doi.org/10.5281/zenodo.25501134) remains separately citable. The citation update on the default branch adds the DOI assigned after publication. It leaves the Lean sources, Comparator configuration and manuscript unchanged.

The main editorial risk is the independent research interest of the finite statements under `1 of the policy. The Challenge proves no virtual chain extension, disk existence, analytic compactness, Floer obstruction theorem or Hodge conjecture. A reader can assess the precise finite content without inferring any of those results from a compiler check. No priority claim has been established.

Before any later submission, inspect the exact public revision, confirm author authorization and run the isolated comparison on a supported host. Registration and the registry's own review remain separate steps.
