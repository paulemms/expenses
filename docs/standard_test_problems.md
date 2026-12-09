# Standard test problems

## Case index

- [Case 1](#test-case-1) — Two-person even split. The participant who did not pay reimburses half the expense.
- [Case 2](#test-case-2) — Three-person uneven split with one unit left over. Alice is first and takes the extra unit.
- [Case 3](#test-case-3) — Three-person even split. Each participant owes 100.
- [Case 7](#test-case-4) — Three-person uneven split with two units left over. Alice and Bob each take one extra.
- [Case 8](#test-case-5) — A zero-value expense leaves no balances to settle.
- [Case 9](#test-case-6) — The payer is the only participant. The credit and debit cancel.
- [Case 10](#test-case-7) — Five-person even split. Four people each reimburse the payer 300.
- [Case 11](#test-case-8) — First expense in a four-case cycle. Bob owes Alice 50 in this case.
- [Case 12](#test-case-9) — Second expense in the cycle. Charlie owes Bob 50 in this case.
- [Case 13](#test-case-10) — Third expense in the cycle. Dave owes Charlie 50 in this case.
- [Case 14](#test-case-11) — Closes the cycle across cases. Alice owes Dave 50 because case IDs settle independently.
- [Case 15](#test-case-12) — Unicode names in a three-person uneven split with two units left over.
- [Case 17](#test-case-13) — Large integer amount. An expense of 1000000 splits into two shares of 500000.
- [Case repeated_expenses_same_people](#test-case-14) — Two people pay the same amount for the same group. Their net balances cancel.
- [Case no_self_payments](#test-case-15) — Two people pay different amounts for the same group. The remaining balance produces one payment between them.
- [Case minimum_payments_for_cycle](#test-case-16) — Three equal expenses form a cycle. Every balance cancels and no payments are needed.
- [Case payer_outside_participants](#test-case-17) — The payer does not share the expense. The two participants reimburse the full 100.
- [Case disjoint_participant_groups](#test-case-18) — Two disjoint groups share one case ID. Each group settles with one payment.
- [Case three_payers](#test-case-19) — Three payers share all expenses. Their credits and shares accumulate across rows, leaving Bob with a zero net balance.
- [Case overlapping_participant_groups](#test-case-20) — Multiple payers and overlapping participant lists produce a case with a three-payment optimum.
- [Case heuristic_counterexample](#test-case-21) — Smallest-group-first uses seven payments on this case. The exact minimum is six.
- [Case greedy_counterexample](#test-case-22) — Largest-debt-to-largest-credit uses five payments on this case. The exact minimum is four.
- [Case greedy_counterexample_seven_people](#test-case-23) — Greedy settles the opposite balances of 5 first. Among the five remaining people it sends 3 to A and leaves E owing two separate payments. Greedy uses five payments overall and the minimum is four.
- [Case nineteen_active_balances](#test-case-24) — Nineteen non-zero balances trigger the default auto fallback to greedy. The exact minimum is ten payments.

<a name="test-case-1"></a>

## Case 1

Two-person even split. The participant who did not pay reimburses half the expense.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 1000 | Alice, Bob |

**Net balances**

| Person | Net balance |
| --- | ---: |
| Alice | +500 |
| Bob | -500 |

**Exact solution (1 payment)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 500 |

<a name="test-case-2"></a>

## Case 2

Three-person uneven split with one unit left over. Alice is first and takes the extra unit.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 1000 | Alice, Bob, Charlie |

**Net balances**

| Person | Net balance |
| --- | ---: |
| Alice | +666 |
| Bob | -333 |
| Charlie | -333 |

**Exact solution (2 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 333 |
| Charlie | Alice | 333 |

<a name="test-case-3"></a>

## Case 3

Three-person even split. Each participant owes 100.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 300 | Alice, Bob, Charlie |

**Net balances**

| Person | Net balance |
| --- | ---: |
| Alice | +200 |
| Bob | -100 |
| Charlie | -100 |

**Exact solution (2 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 100 |
| Charlie | Alice | 100 |

<a name="test-case-4"></a>

## Case 7

Three-person uneven split with two units left over. Alice and Bob each take one extra.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 2000 | Alice, Bob, Charlie |

**Net balances**

| Person | Net balance |
| --- | ---: |
| Alice | +1333 |
| Bob | -667 |
| Charlie | -666 |

**Exact solution (2 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 667 |
| Charlie | Alice | 666 |

<a name="test-case-5"></a>

## Case 8

A zero-value expense leaves no balances to settle.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 0 | Alice, Bob |

**Net balances**

| Person | Net balance |
| --- | ---: |
| Alice | 0 |
| Bob | 0 |

**Exact solution** — no payments required.

<a name="test-case-6"></a>

## Case 9

The payer is the only participant. The credit and debit cancel.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 100 | Alice |

**Net balances**

| Person | Net balance |
| --- | ---: |
| Alice | 0 |

**Exact solution** — no payments required.

<a name="test-case-7"></a>

## Case 10

Five-person even split. Four people each reimburse the payer 300.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 1500 | Alice, Bob, Charlie, Dave, Eve |

**Net balances**

| Person | Net balance |
| --- | ---: |
| Alice | +1200 |
| Bob | -300 |
| Charlie | -300 |
| Dave | -300 |
| Eve | -300 |

**Exact solution (4 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 300 |
| Charlie | Alice | 300 |
| Dave | Alice | 300 |
| Eve | Alice | 300 |

<a name="test-case-8"></a>

## Case 11

First expense in a four-case cycle. Bob owes Alice 50 in this case.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 100 | Alice, Bob |

**Net balances**

| Person | Net balance |
| --- | ---: |
| Alice | +50 |
| Bob | -50 |

**Exact solution (1 payment)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 50 |

<a name="test-case-9"></a>

## Case 12

Second expense in the cycle. Charlie owes Bob 50 in this case.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Bob | 100 | Bob, Charlie |

**Net balances**

| Person | Net balance |
| --- | ---: |
| Bob | +50 |
| Charlie | -50 |

**Exact solution (1 payment)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Charlie | Bob | 50 |

<a name="test-case-10"></a>

## Case 13

Third expense in the cycle. Dave owes Charlie 50 in this case.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Charlie | 100 | Charlie, Dave |

**Net balances**

| Person | Net balance |
| --- | ---: |
| Charlie | +50 |
| Dave | -50 |

**Exact solution (1 payment)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Dave | Charlie | 50 |

<a name="test-case-11"></a>

## Case 14

Closes the cycle across cases. Alice owes Dave 50 because case IDs settle independently.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Dave | 100 | Dave, Alice |

**Net balances**

| Person | Net balance |
| --- | ---: |
| Dave | +50 |
| Alice | -50 |

**Exact solution (1 payment)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Alice | Dave | 50 |

<a name="test-case-12"></a>

## Case 15

Unicode names in a three-person uneven split with two units left over.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice Müller | 2000 | Alice Müller, Böb, Çarlie |

**Net balances**

| Person | Net balance |
| --- | ---: |
| Alice Müller | +1333 |
| Böb | -667 |
| Çarlie | -666 |

**Exact solution (2 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Böb | Alice Müller | 667 |
| Çarlie | Alice Müller | 666 |

<a name="test-case-13"></a>

## Case 17

Large integer amount. An expense of 1000000 splits into two shares of 500000.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 1000000 | Alice, Bob |

**Net balances**

| Person | Net balance |
| --- | ---: |
| Alice | +500000 |
| Bob | -500000 |

**Exact solution (1 payment)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 500000 |

<a name="test-case-14"></a>

## Case repeated_expenses_same_people

Two people pay the same amount for the same group. Their net balances cancel.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 100 | Alice, Bob |
| Bob | 100 | Alice, Bob |

**Net balances**

| Person | Net balance |
| --- | ---: |
| Alice | 0 |
| Bob | 0 |

**Exact solution** — no payments required.

<a name="test-case-15"></a>

## Case no_self_payments

Two people pay different amounts for the same group. The remaining balance produces one payment between them.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 200 | Alice, Bob |
| Bob | 100 | Alice, Bob |

**Net balances**

| Person | Net balance |
| --- | ---: |
| Alice | +50 |
| Bob | -50 |

**Exact solution (1 payment)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 50 |

<a name="test-case-16"></a>

## Case minimum_payments_for_cycle

Three equal expenses form a cycle. Every balance cancels and no payments are needed.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 100 | Alice, Bob |
| Bob | 100 | Bob, Charlie |
| Charlie | 100 | Charlie, Alice |

**Net balances**

| Person | Net balance |
| --- | ---: |
| Alice | 0 |
| Bob | 0 |
| Charlie | 0 |

**Exact solution** — no payments required.

<a name="test-case-17"></a>

## Case payer_outside_participants

The payer does not share the expense. The two participants reimburse the full 100.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Dave | 100 | Alice, Bob |

**Net balances**

| Person | Net balance |
| --- | ---: |
| Dave | +100 |
| Alice | -50 |
| Bob | -50 |

**Exact solution (2 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Alice | Dave | 50 |
| Bob | Dave | 50 |

<a name="test-case-18"></a>

## Case disjoint_participant_groups

Two disjoint groups share one case ID. Each group settles with one payment.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 100 | Alice, Bob |
| Charlie | 100 | Charlie, Dave |

**Net balances**

| Person | Net balance |
| --- | ---: |
| Alice | +50 |
| Bob | -50 |
| Charlie | +50 |
| Dave | -50 |

**Exact solution (2 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Bob | Alice | 50 |
| Dave | Charlie | 50 |

<a name="test-case-19"></a>

## Case three_payers

Three payers share all expenses. Their credits and shares accumulate across rows, leaving Bob with a zero net balance.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 100 | Alice, Bob, Charlie |
| Bob | 150 | Alice, Bob, Charlie |
| Charlie | 200 | Alice, Bob, Charlie |

**Net balances**

| Person | Net balance |
| --- | ---: |
| Alice | -51 |
| Bob | 0 |
| Charlie | +51 |

**Exact solution (1 payment)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Alice | Charlie | 51 |

<a name="test-case-20"></a>

## Case overlapping_participant_groups

Multiple payers and overlapping participant lists produce a case with a three-payment optimum.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| Alice | 500 | Alice, Bob, Charlie, Dave |
| Bob | 300 | Alice, Bob, Charlie |
| Charlie | 200 | Alice, Charlie |

**Net balances**

| Person | Net balance |
| --- | ---: |
| Alice | +175 |
| Bob | +75 |
| Charlie | -125 |
| Dave | -125 |

**Exact solution (3 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| Charlie | Alice | 125 |
| Dave | Alice | 50 |
| Dave | Bob | 75 |

<a name="test-case-21"></a>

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

**Net balances**

| Person | Net balance |
| --- | ---: |
| A | +4 |
| C | -9 |
| E | +5 |
| B | +1 |
| F | -6 |
| G | +2 |
| H | -6 |
| I | +21 |
| D | -12 |

**Exact solution (6 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| C | I | 9 |
| D | I | 12 |
| F | A | 4 |
| F | G | 2 |
| H | B | 1 |
| H | E | 5 |

<a name="test-case-22"></a>

## Case greedy_counterexample

Largest-debt-to-largest-credit uses five payments on this case. The exact minimum is four.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| A | 8 | D |
| B | 1 | D |
| B | 6 | E |
| C | 2 | E |
| C | 4 | F |

**Net balances**

| Person | Net balance |
| --- | ---: |
| A | +8 |
| D | -9 |
| B | +7 |
| E | -8 |
| C | +6 |
| F | -4 |

**Exact solution (4 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| D | B | 3 |
| D | C | 6 |
| E | A | 8 |
| F | B | 4 |

<a name="test-case-23"></a>

## Case greedy_counterexample_seven_people

Greedy settles the opposite balances of 5 first. Among the five remaining people it sends 3 to A and leaves E owing two separate payments. Greedy uses five payments overall and the minimum is four.

| Payer | Amount | Participants (in order) |
| --- | ---: | --- |
| A | 4 | D, E |
| B | 3 | C |
| F | 5 | G |

**Net balances**

| Person | Net balance |
| --- | ---: |
| A | +4 |
| D | -2 |
| E | -2 |
| B | +3 |
| C | -3 |
| F | +5 |
| G | -5 |

**Exact solution (4 payments)**

| Sender | Recipient | Amount |
| --- | --- | ---: |
| C | B | 3 |
| D | A | 2 |
| E | A | 2 |
| G | F | 5 |

<a name="test-case-24"></a>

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

**Net balances**

| Person | Net balance |
| --- | ---: |
| P0 | +1 |
| P1 | -1 |
| P2 | +1 |
| P3 | -1 |
| P4 | +1 |
| P5 | -1 |
| P6 | +1 |
| P7 | -1 |
| P8 | +1 |
| P9 | -1 |
| P10 | +1 |
| P11 | -1 |
| P12 | +1 |
| P13 | -1 |
| P14 | +1 |
| P15 | -1 |
| P16 | +2 |
| P17 | -1 |
| P18 | -1 |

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
