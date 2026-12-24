import subprocess
import sys
import tempfile
import time
from pathlib import Path
from timeit import timeit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from contactmanagercli.analyzers import ContactBook


def measure_functions():
    book = ContactBook.from_json(ROOT / "data" / "input.json")
    functions = {
        "group_by_category": book.group_by_category,
        "count_email_domains": book.count_email_domains,
    }

    print("\nЗамер отдельных функций (1000 вызовов):")
    for name, function in functions.items():
        elapsed = timeit(function, number=1000)
        print(
            f"{name}: {elapsed:.6f} сек за 1000 вызовов; "
            f"{elapsed / 1000:.8f} сек за один вызов"
        )


def measure_modes():
    print("\nСравнение режимов CLI (5 запусков каждого режима):")
    with tempfile.TemporaryDirectory() as temp_dir:
        output_path = Path(temp_dir) / "output.json"
        for mode in ("process", "analyze", "stats"):
            command = [
                sys.executable,
                str(ROOT / "main.py"),
                "--input", str(ROOT / "data" / "input.json"),
                "--output", str(output_path),
                "--mode", mode,
            ]
            durations = []
            for _ in range(5):
                start = time.perf_counter()
                completed = subprocess.run(
                    command,
                    cwd=ROOT,
                    capture_output=True,
                    text=True,
                )
                durations.append(time.perf_counter() - start)
                if completed.returncode != 0:
                    raise RuntimeError(
                        f"Режим {mode} завершился с кодом {completed.returncode}: "
                        f"{completed.stderr or completed.stdout}"
                    )

            average = sum(durations) / len(durations)
            print(f"{mode}: среднее {average:.6f} сек; замеры: {durations}")


if __name__ == "__main__":
    measure_functions()
    measure_modes()
