import os
import runpy
import argparse
from pathlib import Path
from statistics import mean, quantiles
from time import perf_counter
from contextlib import redirect_stdout


def create_problem_skeleton(curr_dir: Path, n: int) -> None:
    """Create a `p{n}` directory with `{n}a.py`, `{n}b.py`, and `input_{n}.txt`.

    Existing files are not overwritten.
    """
    problem_directory = curr_dir / f"p{n}"
    try:
        problem_directory.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        print(f"Failed to create directory {problem_directory}: {exc}")
        return

    files = [f"{n}a.py", f"{n}b.py", f"input_{n}.txt"]
    created_any = False
    for name in files:
        path = problem_directory / name
        if not path.exists():
            try:
                path.write_text("")
                print(f"Created: {path}")
                created_any = True
            except OSError as exc:
                print(f"Failed to create file {path}: {exc}")
        else:
            print(f"Exists, skipped: {path}")

    if not created_any:
        print(f"All files already existed in {problem_directory}")


def run_performance_mode(selected: list[int] | None = None, num_runs: int = 5) -> None:
    """Measure performance for problem directories.

    If `selected` is provided, only problem directories with those numbers are measured.
    Otherwise, measures all problems in the range 1..12.
    """
    curr_dir = Path(__file__).parent.resolve()

    for problem_number in range(1, 12 + 1) if selected is None else selected:
        problem_directory = curr_dir / f"p{problem_number}"
        if not problem_directory.exists():
            # skip missing directories silently
            continue

        for file in problem_directory.iterdir():
            if file.suffix != ".py":
                continue

            os.chdir(problem_directory)
            run_times: list[float] = []

            for _ in range(num_runs):
                with open(os.devnull, "w") as nul:
                    with redirect_stdout(nul):
                        start_time = perf_counter()
                        runpy.run_path(file.name)
                        end_time = perf_counter()

                run_times.append(end_time - start_time)

            os.chdir(curr_dir)

            # calculating mean after dropping top and bottom quartile
            if len(run_times) < 4:
                raise ValueError(
                    "Quartile metric requires at least 4 runs. Increase --num_runs."
                )

            # Use inclusive method for small samples
            q1, q2, q3 = quantiles(run_times, n=4, method="inclusive")
            middle_times = [t for t in run_times if q1 <= t <= q3]
            if not middle_times:
                raise ValueError(
                    "No samples in interquartile range after filtering; increase --num_runs."
                )
            trimmed_mean = mean(middle_times)

            print(f"Problem {file.stem}: {trimmed_mean:.4f}s")


def main() -> None:
    curr_dir = Path(__file__).parent.resolve()

    parser = argparse.ArgumentParser(
        description="Measure performance of Advent of Code problem solutions or create problem skeletons."
    )
    parser.add_argument(
        "-c",
        "--create",
        type=int,
        help="Create problem skeleton for problem number N (1-12)",
    )
    parser.add_argument(
        "-o",
        "--only",
        nargs="+",
        type=int,
        metavar="N",
        help="Only measure these problem numbers (space-separated list)",
    )
    parser.add_argument(
        "-n",
        "--num_runs",
        type=int,
        default=1000,
        help="Benchmark runs per problem (used for timing and quartile trimming)",
    )

    args = parser.parse_args()

    if args.create is not None:
        n = int(args.create)
        if not (1 <= n <= 12):
            print("--create N requires 1 <= N <= 12")
            return

        create_problem_skeleton(curr_dir, n)
        return

    if args.only is not None:
        selected = sorted(set(int(x) for x in args.only if 1 <= x <= 12))
        run_performance_mode(selected, args.num_runs)
        return

    # Default: measure all problems
    run_performance_mode(num_runs=args.num_runs)


if __name__ == "__main__":
    main()
