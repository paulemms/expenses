"""Implement the 'Direct payment formulation' from the expenses complexity notes."""

from itertools import product
from sys import float_info
from typing import List

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix

from settle_expenses import Expense, Payment, net_balances


def settle_expenses_milp(expenses: List[Expense]) -> List[Payment]:
    """Minimise the number of debtor-to-creditor payments using SciPy and HiGHS.

    Raise ValueError for balances outside the exact integer range of a double
    and RuntimeError if the solver fails or the settlement is inconsistent.
    """
    balances = net_balances(expenses)
    if any(abs(balance) > 2 ** float_info.mant_dig for balance in balances.values()):
        raise ValueError("Balances exceed the exact integer range of SciPy's double precision")

    values = np.fromiter(balances.values(), dtype=float, count=len(balances))
    supplies = -values[values < 0]
    demands = values[values > 0]
    if supplies.size == 0:
        return []

    debtor_count, creditor_count = supplies.size, demands.size
    person_count = debtor_count + creditor_count
    pair_count = debtor_count * creditor_count
    variable_count = 2 * pair_count

    # Columns hold amounts p_ij followed by indicators u_ij in the same pair order.
    # Each pair adds a linking row p_ij <= min(-b_i, b_j) * u_ij.
    capacities = np.minimum.outer(supplies, demands)
    rows = []
    columns = []
    coefficients = []
    for index, (debtor, creditor) in enumerate(np.ndindex(capacities.shape)):
        creditor_row = debtor_count + creditor
        link_row = person_count + index
        rows.extend((debtor, creditor_row, link_row, link_row))
        columns.extend((index, index, index, pair_count + index))
        coefficients.extend((1, 1, 1, -capacities[debtor, creditor]))

    matrix = coo_matrix(
        (coefficients, (rows, columns)),
        shape=(person_count + pair_count, variable_count),
    ).tocsc()
    objective = np.zeros(variable_count)
    objective[pair_count:] = 1
    upper_bounds = np.full(variable_count, np.inf)
    upper_bounds[pair_count:] = 1
    constraints = LinearConstraint(
        matrix,
        np.concatenate((supplies, demands, np.full(pair_count, -np.inf))),
        np.concatenate((supplies, demands, np.zeros(pair_count))),
    )
    result = milp(
        c=objective,
        integrality=np.ones(variable_count, dtype=int),
        bounds=Bounds(0, upper_bounds),
        constraints=constraints,
        options={"mip_rel_gap": 0.0},
    )
    if not result.success:
        raise RuntimeError(f"SciPy could not prove a minimum-payment settlement: {result.message}")

    people = np.array(list(balances), dtype=object)
    pairs = product(people[values < 0], people[values > 0])
    payments = []
    for (debtor, creditor), value in zip(pairs, result.x[:pair_count]):
        amount = round(value)
        if amount > 0:
            payments.append({"sender": debtor, "recipient": creditor, "amount": amount})
            balances[debtor] += amount
            balances[creditor] -= amount

    if any(balances.values()) or len(payments) != round(result.fun):
        raise RuntimeError("SciPy returned an inconsistent integer settlement")
    return payments
