# The Expenses Settlement Problem

This repository contains algorithms for calculating the minimum number of payments required to settle a collection of shared expenses. In general, this is a combinatorial optimisation problem that is NP-hard.

## Overview

Suppose an input file `inputs.csv` contains

```csv
case_id,payer,amount,participants
1,Alice,1000,Alice;Bob;Charlie
2,Bob,500,Bob;Dave
2,Dave,200,Bob;Dave
3,Alice,300,Eve;Bob;Charlie
```

All amounts are dimensionless integers.

The script `run_csv_tests.py` calculates each person's net balance (total paid minus total owed) for each independent case. It then produces a list of payments that settles everyone in each case.

The default `--method="auto"` uses method `"exact2"` to find the fewest payments possible for up to 18 people with non-zero balances, then warns and falls back to `"greedy"` above that threshold. The `"greedy"` method does not necessarily return the fewest payments.

```bash
python run_csv_tests.py inputs.csv --method=auto
```

Expected output (payment order may vary):

```text
Case 1:
  Bob -> Alice: 333
  Charlie -> Alice: 333
Case 2:
  Dave -> Bob: 150
Case 3:
  Eve -> Alice: 100
  Bob -> Alice: 100
  Charlie -> Alice: 100

All cases settled successfully.
```

The methods availexaable are shown below.

| Method | Description | Time | Space | Guaranteed minimal? |
|--------|-------------|------|-------|---------------------|
| `exact0` | Recursive zero-sum partition search without caching. Suitable only for small inputs. | 2^Θ(n log n) | O(n) | Yes |
| `exact1` | Bottom-up bitmask dynamic programming with cached results for each subset, practical up to about 18 non-zero balances. | O(3^n) | O(2^n) | Yes |
| `exact2` | Bottom-up bitmask dynamic programming with cached results, adding one person at a time to maximize zero-sum group boundaries. No enforced size limit. | O(n*2^n) | O(2^n) | Yes |
| `smallest_first` | Selects disjoint zero-sum groups in increasing order of size. | O(n*2^n) | O(n*2^n) | No |
| `greedy` | Greedy matching of the largest debtor to the largest creditor across all balances. | O(n log n) | O(n) | No |
| `auto` | Uses `exact2` for 18 or fewer non-zero balances, then warns and falls back to `greedy` for larger inputs. | Varies | Varies | For eligible inputs |

## Implementation

The script `run_csv_tests.py` uses the module `settle_expenses`.

Function `net_balances(expenses)` sums paid minus owed per person. Uneven splits distribute the remainder one at a time to **earlier** participants (CSV order) via `divmod(amount, n)`:

```
11 among ["A", "B"] → A gets 6, B gets 5
```

With `n` non-zero balances, the minimum payment count is `n − c`, where `c` is the maximum number of groups in a zero-sum partition. A zero-sum group of size `k` can be settled with at most `k − 1` payments.

Function `settle_expenses(expenses, method)` selects the algorithm through its `method` argument. Method `exact2` finds the maximum group count by considering orderings of the people. Each return of the running balance to zero marks a group boundary. It caches the best boundary count for each subset, trying each person as the last person added. This uses at most `n` transitions per subset, giving O(n*2^n) time, while method `exact1` considers whole candidate groups and takes O(3^n) time.

## Create training data with exact2

Run the [sample script](generate_training_data.py) to generate 1,000
reproducible problems with seed 42. Edit the settings in the script to
change the number of problems, group sizes, maximum bill, seed or output
prefix. Existing files are protected.

```bash
python generate_training_data.py
```

The script creates two UTF-8 files in the project's top-level `data` folder.

- `data/train_expenses.csv` holds the original expense rows and the minimum payment
  count for each case. It can be read by `parse_csv`.
- `data/train_actions.csv` has one row per legal first payment. A debtor pays a
  creditor the smaller of the debt and credit. A settled case has no actions.

You can also generate the same sample from the command line or label an
existing expense CSV. Use a fresh output prefix for each run.

```bash
python training_data.py generate train 1000 42
python training_data.py label tests/data/standard_test_problems.csv standard
```

For the Chapter 3 classifier, use `sender_balance`, `recipient_balance`,
`amount` and `other_balances` as inputs. The last field contains the remaining
people's non-zero balances in ascending order, separated by semicolons.
The target `loss` is **0** for every first move that preserves the minimum
and **1** for a move that forces one extra payment. The identity is
`loss = 1 + remaining_minimum - minimum_payments`. Keep both minimum counts
out of the features. Keep all rows for a single ledger in the same split
when separating training and validation data.

By default each problem has 4 to 10 people with non-zero balances. Append a
fixed size after the seed for equally sized inputs, for example
`python training_data.py generate six 500 42 6`. The generator mixes bills
shared across the whole group with bills drawn within independent groups.
This brings both optimal and costly first moves into the training data.

The Python API yields one labelled problem at a time.

```python
from training_data import generate_training_set, label_problem, write_training_set

problems = generate_training_set(500, min_people=5, max_people=9, max_amount=200, seed=7)
write_training_set("sample", problems)

problem = label_problem([{"payer": "A", "amount": 10, "participants": ["B", "C"]}])
print(problem["balances"], problem["minimum_payments"], problem["actions"])
```

The module uses one `exact2` table per problem, including all tied optimal
choices. Time and memory grow exponentially with the number of active
people. Start small. Training labels always use the exact solver, even
above the threshold where `auto` switches to `greedy`.

## Requirements

- Python 3.8+
- Standard library only (`csv`, `heapq`, `itertools`, `unittest`, `sys`)

## Tests

```bash
python -m unittest discover -v
```
