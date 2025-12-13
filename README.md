# Advent of Code 2025

This repository is an **Advent of Code 2025** solution workspace with a CLI utility for managing and benchmarking solutions.

## Repository Structure

The repo organizes each day's puzzle into separate directories:
- **`p{n}/`** folders contain each problem (p1, p2, p3, etc.)
- Each folder has:
  - `{n}a.py` - Part A solution
  - `{n}b.py` - Part B solution
  - `input_{n}.txt` - Puzzle input

## CLI Usage for `main.py`

**1. Create new problem skeleton:**
```bash
python main.py -c <number>
python main.py --create <number>
```
Creates a new `p{n}` directory with empty solution files and input file (numbers 1-12).

Example: `python main.py -c 4` creates `p4/4a.py`, `p4/4b.py`, and `p4/input_4.txt`

**2. Benchmark all solutions:**
```bash
python main.py
```
Runs all solutions (p1-p12) 5 times each, drops the fastest and slowest runs, and reports the trimmed mean execution time.

**3. Benchmark specific problems:**
```bash
python main.py -o <number1> <number2> ...
python main.py --only <number1> <number2> ...
```
Measures performance only for the specified problem numbers.

Example: `python main.py -o 1 3 5` benchmarks only problems 1, 3, and 5

The performance mode suppresses output and focuses purely on execution timing.

## Benchmark
```bash
python main.py -n 64
```
```
Problem 1a: 0.0014s
Problem 1b: 0.0018s
Problem 2a: 0.3445s
Problem 2b: 1.3973s
Problem 3a: 0.0018s
Problem 3b: 0.0033s
Problem 4a: 0.0078s
Problem 4b: 0.1037s
Problem 5a: 0.0063s
Problem 5b: 0.0005s
Problem 6a: 0.0012s
Problem 6b: 0.0177s
Problem 7a: 0.0022s
Problem 7b: 0.0081s
```
