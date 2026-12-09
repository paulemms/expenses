# Standard test problems

## Case 1

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 1000 | Alice, Bob |

**Exact solution (1 payment)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 500 |

## Case 2

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 1000 | Alice, Bob, Charlie |

**Exact solution (2 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 333 |
| Charlie | Alice | 333 |

## Case 3

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 300 | Alice, Bob, Charlie |

**Exact solution (2 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 100 |
| Charlie | Alice | 100 |

## Case 4

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 100 | Alice, Bob, Charlie, Dave |

**Exact solution (3 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 25 |
| Charlie | Alice | 25 |
| Dave | Alice | 25 |

## Case 5

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Bob | 500 | Bob, Charlie |

**Exact solution (1 payment)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Charlie | Bob | 250 |

## Case 6

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Charlie | 750 | Charlie, Dave, Eve |

**Exact solution (2 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Dave | Charlie | 250 |
| Eve | Charlie | 250 |

## Case 7

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 2000 | Alice, Bob, Charlie |

**Exact solution (2 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 667 |
| Charlie | Alice | 666 |

## Case 8

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 0 | Alice, Bob |

**Exact solution** — no payments required.

## Case 9

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 100 | Alice |

**Exact solution** — no payments required.

## Case 10

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 1500 | Alice, Bob, Charlie, Dave, Eve |

**Exact solution (4 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 300 |
| Charlie | Alice | 300 |
| Dave | Alice | 300 |
| Eve | Alice | 300 |

## Case 11

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 100 | Alice, Bob |

**Exact solution (1 payment)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 50 |

## Case 12

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Bob | 100 | Bob, Charlie |

**Exact solution (1 payment)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Charlie | Bob | 50 |

## Case 13

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Charlie | 100 | Charlie, Dave |

**Exact solution (1 payment)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Dave | Charlie | 50 |

## Case 14

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Dave | 100 | Dave, Alice |

**Exact solution (1 payment)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Alice | Dave | 50 |

## Case 15

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice Müller | 2000 | Alice Müller, Böb, Çarlie |

**Exact solution (2 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Böb | Alice Müller | 667 |
| Çarlie | Alice Müller | 666 |

## Case 16

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Älice | 1500 | Älice, Böb, Çarlie |

**Exact solution (2 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Böb | Älice | 500 |
| Çarlie | Älice | 500 |

## Case 17

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 1000000 | Alice, Bob |

**Exact solution (1 payment)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 500000 |

## Case 18

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 999 | Alice, Bob, Charlie |

**Exact solution (2 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 333 |
| Charlie | Alice | 333 |

## Case 19

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 100 | Alice, Bob |

**Exact solution (1 payment)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 50 |

## Case 20

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Bob | 200 | Bob, Charlie, Dave |

**Exact solution (2 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Charlie | Bob | 67 |
| Dave | Bob | 66 |

## Case uneven_split

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 100 | Alice, Bob, Charlie |

**Exact solution (2 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 33 |
| Charlie | Alice | 33 |

## Case repeated_expenses_same_people

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 100 | Alice, Bob |
| Bob | 100 | Alice, Bob |

**Exact solution** — no payments required.

## Case no_self_payments

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 200 | Alice, Bob |
| Bob | 100 | Alice, Bob |

**Exact solution (1 payment)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 50 |

## Case minimum_payments_for_cycle

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 100 | Alice, Bob |
| Bob | 100 | Bob, Charlie |
| Charlie | 100 | Charlie, Alice |

**Exact solution** — no payments required.

## Case unicode_names

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice Müller | 200 | Alice Müller, Böb, Çarlie |

**Exact solution (2 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Böb | Alice Müller | 67 |
| Çarlie | Alice Müller | 66 |

## Case payer_outside_participants

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Dave | 100 | Alice, Bob |

**Exact solution (2 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Alice | Dave | 50 |
| Bob | Dave | 50 |

## Case disjoint_participant_groups

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 100 | Alice, Bob |
| Charlie | 100 | Charlie, Dave |

**Exact solution (2 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 50 |
| Dave | Charlie | 50 |

## Case three_payers

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 100 | Alice, Bob, Charlie |
| Bob | 150 | Alice, Bob, Charlie |
| Charlie | 200 | Alice, Bob, Charlie |

**Exact solution (1 payment)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Alice | Charlie | 51 |

## Case overlapping_participant_groups

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 500 | Alice, Bob, Charlie, Dave |
| Bob | 300 | Alice, Bob, Charlie |
| Charlie | 200 | Alice, Charlie |

**Exact solution (3 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Charlie | Alice | 125 |
| Dave | Alice | 50 |
| Dave | Bob | 75 |

## Case heuristic_counterexample

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| A | 8 | A, C |
| E | 10 | E, C |
| B | 2 | B, F |
| G | 4 | G, H |
| I | 24 | I, D |
| I | 10 | I, F |
| I | 8 | I, H |

**Exact solution (6 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| C | I | 9 |
| D | I | 12 |
| F | A | 4 |
| F | G | 2 |
| H | B | 1 |
| H | E | 5 |

## Case greedy_counterexample

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| A | 8 | D |
| B | 1 | D |
| B | 6 | E |
| C | 2 | E |
| C | 4 | F |

**Exact solution (4 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| D | B | 3 |
| D | C | 6 |
| E | A | 8 |
| F | B | 4 |

## Case nineteen_active_balances

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| P0 | 2 | P0, P1 |
| P2 | 2 | P2, P3 |
| P4 | 2 | P4, P5 |
| P6 | 2 | P6, P7 |
| P8 | 2 | P8, P9 |
| P10 | 2 | P10, P11 |
| P12 | 2 | P12, P13 |
| P14 | 2 | P14, P15 |
| P16 | 4 | P16, P17, P18 |

**Exact solution (10 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| P1 | P0 | 1 |
| P11 | P10 | 1 |
| P13 | P12 | 1 |
| P15 | P14 | 1 |
| P17 | P16 | 1 |
| P18 | P16 | 1 |
| P3 | P2 | 1 |
| P5 | P4 | 1 |
| P7 | P6 | 1 |
| P9 | P8 | 1 |
