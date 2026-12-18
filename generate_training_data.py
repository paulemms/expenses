"""Generate a reproducible sample of expense problems labelled by exact2."""

from pathlib import Path

from training_data import generate_training_set, write_training_set


def main() -> None:
    """Write the sample expense and action CSVs in the project's data folder."""
    data_dir = Path(__file__).resolve().parent / "data"
    data_dir.mkdir(exist_ok=True)
    prefix = data_dir / "train"
    problems = generate_training_set(
        count=1000,
        min_people=4,
        max_people=10,
        max_amount=100,
        seed=42,
    )

    try:
        cases, actions = write_training_set(str(prefix), problems)
    except FileExistsError as error:
        raise SystemExit(f"{error}. Choose a new prefix in this script.") from None

    print(f"{cases:,} problems in {prefix}_expenses.csv")
    print(f"{actions:,} labelled payments in {prefix}_actions.csv")


if __name__ == "__main__":
    main()
