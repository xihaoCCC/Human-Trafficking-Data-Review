# Human-Trafficking-Data-Review

## The Human Trafficking Data Landscape: A Comparative Assessment of Public Resources and Their Limits for AI and Data Science Research

Working research inventory, 20 December 2026. This repository contains original comparative annotations, public links and aggregate calculations. No individual source records are distributed. The inventory is a purposive sample. Counts describe releases and reporting systems, not population prevalence.

### Find a resource

1. Start with [sources.csv](sources.csv) for access routes and [assessment.csv](assessment.csv) for the observation unit, sampling process, possible uses and main limitation. Join on the persistent ID. A = victim or relationship, B = international statistics, C = national reporting, D = legal texts, E = policy.
2. Check [methods](METHODS.md) before interpreting a cell. [Screening decisions](screening.csv) cover additional candidates outside the working set.
3. [Numerical profiles](results/metrics.csv) and [input checksums](results/sha256.csv) describe the 12 automatically retrieved resources. Two additional profiles are in [additional.csv](results/additional.csv). The other five are documented through public samples or index entries. They have no inferred corpus-wide counts.

### Reproduce

Use Python 3.11+ with Poppler (pdftotext) installed. Review each provider's access conditions first. The commands retrieve substantial public files, including a compressed Canadian crime table. Use private storage with appropriate safeguards. A cache file named by ID will be reused.
 
    python -m pip install -r requirements.txt
    python profile_resources.py ../private-cache
    python validate.py ../private-cache
    python sensitivity.py ../private-cache
    python additional.py ../manual-inputs
    git diff -- results/

Use an unchanged checkout for comparison. A changed hash means the bytes differ. Inspect release versions and schema before comparing results. If access fails, obtain the same file from its provider or report the failure. Do not fill in guessed figures.

[Coding sensitivity](results/sensitivity.csv) shows how two rules change the observations available for analysis. See the methods for denominators.

### Attribution

Cite the original producer and release for data. Cite this inventory and its version for the comparative coding, resource selection and computed profiles. Use the commit permalink for an exact snapshot. This is a preliminary research artifact, not a peer-reviewed publication. Provider rights and conditions apply separately from this repository's license.

### Manual inputs

For the additional.py step only, put the three D.4 CSVs and both E.4 Stata downloads (retain the Stata 13 ZIP) in a separate private manual-inputs folder. Use the DOI links in sources.csv and [this filename list](results/additional_hashes.csv). Do not upload these inputs to GitHub. The D.4 files may contain sensitive personal information. No individual judgments are needed.
