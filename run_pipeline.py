"""
Runs the full Bank Marketing Predictive Analytics pipeline end-to-end, in order.
Each stage is a separate, independently runnable script in src/.
Stops immediately if any stage fails (e.g., validation failure) rather than continuing on bad data.
"""
import subprocess
import sys
import time

STAGES = [
    ("Data Validation", "src/data_validation.py"),
    ("Data Cleaning", "src/data_cleaning.py"),
    ("Exploratory Data Analysis", "src/eda.py"),
    ("Feature Engineering", "src/feature_engineering.py"),
    ("Modeling & Evaluation", "src/modeling.py"),
]


def run_stage(name, script):
    print(f"\n{'='*70}\nSTAGE: {name}  ({script})\n{'='*70}")
    t0 = time.time()
    result = subprocess.run([sys.executable, script])
    elapsed = time.time() - t0
    if result.returncode != 0:
        print(f"\nSTAGE FAILED: {name} (exit code {result.returncode}) after {elapsed:.1f}s")
        sys.exit(result.returncode)
    print(f"\nSTAGE OK: {name} ({elapsed:.1f}s)")


def main():
    overall_start = time.time()
    for name, script in STAGES:
        run_stage(name, script)
    print(f"\n{'='*70}\nPIPELINE COMPLETE in {time.time()-overall_start:.1f}s\n{'='*70}")
    print("See reports/ for human-readable output and outputs/ / data/predictions/ / models/ for artifacts.")


if __name__ == "__main__":
    main()
