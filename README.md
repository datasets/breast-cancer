This is the Ljubljana breast cancer dataset, a small classic for teaching machine learning: nine clinical attributes for each record and whether the cancer came back. It did in half the records with the most aggressive tumours, against one in five of the rest. This is not the Wisconsin dataset. Historical categorical breast-cancer recurrence data from OpenML dataset 13, version 1, originating with Zwitter and Soklic at the Institute of Oncology, Ljubljana. This package preserves its existing **272 distinct-pattern edition**. It is not a current clinical dataset.

## What stands out

In these 272 distinct records, 52% of patients with grade 3 tumours had a recurrence, against 18% (grade 1) and 21% (grade 2). The records are distinct attribute patterns, not the original 286 patients, so these are not clinical recurrence rates.

The primary OpenML file has 286 records but only 272 distinct combinations of the recorded attributes and class. This package already contained those 272 distinct combinations. Identical patterns may represent separate people: deduplication is not justified by this observation, and this edition should not reproduce the original frequencies, prevalence or class balance.

## Data

[Download the CSV](data/breast-cancer.csv). Each row contains nine categorical attributes plus the recurrence class. The dataset has no patient identifier. Missing source `?` values become empty cells. Only `node-caps` and `irradiat` convert exact `yes`/`no` values to `true`/`false`; other labels and column names retain their source spelling. OpenML uses underscores in `breast-quad` categories, while UCI’s documentation uses hyphens.

This repair corrects an old global text replacement that changed `menopause`, `inv-nodes`, `node-caps`, `premeno` and `no-recurrence-events` into words containing `false`. It preserves the same 272 rows, their order, existing binary meaning and missing values. It adds no clinical interpretation.

## Source and licence

Zwitter, M., and Soklic, M. (1988), *Breast Cancer*, UCI Machine Learning Repository. [DOI](https://doi.org/10.24432/C51P4M). The [primary documentation](https://archive.ics.uci.edu/dataset/14/breast+cancer) lists 286 records and the canonical attributes/categories; UCI provides the dataset under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit Zwitter and Soklic and the Institute of Oncology, University Medical Centre, Ljubljana when reusing it.

The exact machine-readable input is [OpenML dataset 13, version 1](https://www.openml.org/api/v1/json/data/13), [ARFF download](https://openml.org/data/v1/download/13/breast-cancer.arff), retrieved 10 December 2026 and preserved in `archive/breast-cancer-openml-13-v1.arff`. OpenML’s metadata says “Public” and identifies the original UCI dataset; the explicit CC BY 4.0 licence above comes from UCI. The earlier package’s PDDL assumption is replaced by this documented source licence.

Source SHA-256: `00d7a136d08c36f1c1386b2deda0485c85a4e80825b7166a039e410ea4660464`.

## Reproduce and upkeep

This is a frozen snapshot, rebuilt without network access or dependencies:

```bash
python3 scripts/main.py
python3 -m unittest discover -s tests -v
```

The build checks the input fingerprint and source shape, converts only the specified binary fields, then retains the first occurrence of each distinct pattern to reproduce the historical 272-row edition. The old live CSV endpoint no longer works and is not used. There is no scheduled refresh. A check-on-push workflow rebuilds the snapshot, runs regression checks and the shared data gate to detect changes in the published files.
