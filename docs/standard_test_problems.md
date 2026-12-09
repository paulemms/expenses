# Standard test problems

## Case 1

Two-person even split. The participant who did not pay reimburses half the expense.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 1000 | Alice, Bob |

**Exact solution (1 payment)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 500 |

## Case 2

Three-person uneven split with one unit left over. Alice is first and takes the extra unit.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 1000 | Alice, Bob, Charlie |

**Exact solution (2 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 333 |
| Charlie | Alice | 333 |

## Case 3

Three-person even split. Each participant owes 100.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 300 | Alice, Bob, Charlie |

**Exact solution (2 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 100 |
| Charlie | Alice | 100 |

## Case 4

Four-person even split. Three people each reimburse the payer 25.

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

Two-person even split with Bob as the payer. Charlie owes Bob 250.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Bob | 500 | Bob, Charlie |

**Exact solution (1 payment)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Charlie | Bob | 250 |

## Case 6

Three-person even split with Charlie as the payer. Dave and Eve each owe Charlie 250.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Charlie | 750 | Charlie, Dave, Eve |

**Exact solution (2 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Dave | Charlie | 250 |
| Eve | Charlie | 250 |

## Case 7

Three-person uneven split with two units left over. Alice and Bob each take one extra.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 2000 | Alice, Bob, Charlie |

**Exact solution (2 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 667 |
| Charlie | Alice | 666 |

## Case 8

A zero-value expense leaves no balances to settle.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 0 | Alice, Bob |

**Exact solution** — no payments required.

## Case 9

The payer is the only participant. The credit and debit cancel.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 100 | Alice |

**Exact solution** — no payments required.

## Case 10

Five-person even split. Four people each reimburse the payer 300.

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

First expense in a four-case cycle. Bob owes Alice 50 in this case.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 100 | Alice, Bob |

**Exact solution (1 payment)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 50 |

## Case 12

Second expense in the cycle. Charlie owes Bob 50 in this case.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Bob | 100 | Bob, Charlie |

**Exact solution (1 payment)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Charlie | Bob | 50 |

## Case 13

Third expense in the cycle. Dave owes Charlie 50 in this case.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Charlie | 100 | Charlie, Dave |

**Exact solution (1 payment)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Dave | Charlie | 50 |

## Case 14

Closes the cycle across cases. Alice owes Dave 50 because case IDs settle independently.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Dave | 100 | Dave, Alice |

**Exact solution (1 payment)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Alice | Dave | 50 |

## Case 15

Unicode names in a three-person uneven split with two units left over.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice Müller | 2000 | Alice Müller, Böb, Çarlie |

**Exact solution (2 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Böb | Alice Müller | 667 |
| Çarlie | Alice Müller | 666 |

## Case 16

Unicode names in a three-person even split, including a payer name that starts with an accented letter.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Älice | 1500 | Älice, Böb, Çarlie |

**Exact solution (2 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Böb | Älice | 500 |
| Çarlie | Älice | 500 |

## Case 17

Large integer amount. An expense of 1000000 splits into two shares of 500000.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 1000000 | Alice, Bob |

**Exact solution (1 payment)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 500000 |

## Case 18

Three-person even split of 999. Each participant owes 333.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 999 | Alice, Bob, Charlie |

**Exact solution (2 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 333 |
| Charlie | Alice | 333 |

## Case 19

Repeats the expenses from case 11 under a separate case ID. Each case settles independently.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 100 | Alice, Bob |

**Exact solution (1 payment)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 50 |

## Case 20

Three-person uneven split with two units left over. Bob and Charlie take the extra units in participant order.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Bob | 200 | Bob, Charlie, Dave |

**Exact solution (2 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Charlie | Bob | 67 |
| Dave | Bob | 66 |

## Case uneven_split

Three-person uneven split of 100. The first participant owes 34 and the others owe 33 each.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 100 | Alice, Bob, Charlie |

**Exact solution (2 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 33 |
| Charlie | Alice | 33 |

## Case repeated_expenses_same_people

Two people pay the same amount for the same group. Their net balances cancel.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 100 | Alice, Bob |
| Bob | 100 | Alice, Bob |

**Exact solution** — no payments required.

## Case no_self_payments

Two people pay different amounts for the same group. The remaining balance produces one payment between them.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 200 | Alice, Bob |
| Bob | 100 | Alice, Bob |

**Exact solution (1 payment)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 50 |

## Case minimum_payments_for_cycle

Three equal expenses form a cycle. Every balance cancels and no payments are needed.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 100 | Alice, Bob |
| Bob | 100 | Bob, Charlie |
| Charlie | 100 | Charlie, Alice |

**Exact solution** — no payments required.

## Case unicode_names

Unicode names are preserved in expenses and payments. The split of 200 allocates two extra units in participant order.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice Müller | 200 | Alice Müller, Böb, Çarlie |

**Exact solution (2 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Böb | Alice Müller | 67 |
| Çarlie | Alice Müller | 66 |

## Case payer_outside_participants

The payer does not share the expense. The two participants reimburse the full 100.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Dave | 100 | Alice, Bob |

**Exact solution (2 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Alice | Dave | 50 |
| Bob | Dave | 50 |

## Case disjoint_participant_groups

Two disjoint groups share one case ID. Each group settles with one payment.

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

Three payers share all expenses. Their credits and shares accumulate across rows, leaving Bob with a zero net balance.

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

Multiple payers and overlapping participant lists produce a case with a three-payment optimum.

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

Smallest-group-first uses seven payments on this case. The exact minimum is six.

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

Largest-debt-to-largest-credit uses five payments on this case. The exact minimum is four.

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

Nineteen non-zero balances trigger the default auto fallback to greedy. The exact minimum is ten payments.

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
