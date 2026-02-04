# Grid Navigation Search Agent

AI agent that navigates a 2D grid using BFS, DFS, and UCS algorithms.

## Requirements

- Python 3.7 or higher
- No external dependencies (uses only standard library)

## How to Run

### Run Tests (Recommended First)
```bash
python3 test_grid_search.py
```

### Run Quick Demo (Compares all 3 algorithms)
```bash
python3 demo_comparison.py
```

### Run a Single Search
```bash
python3 grid_search_agent.py -m 10 -n 10 --start "0,0" --goal "9,9" \
  --min-cost 1.0 --max-cost 10.0 --seed 42 --algorithm ucs
```

**Parameters:**
- `-m` : Number of rows
- `-n` : Number of columns
- `--start` : Start position as "row,col"
- `--goal` : Goal position as "row,col"
- `--min-cost` : Minimum move cost
- `--max-cost` : Maximum move cost
- `--seed` : Random seed
- `--algorithm` : Choose `bfs`, `dfs`, or `ucs`

### Run Full Experiments (90 runs)
```bash
python3 run_experiments.py
```

Creates `experiments/` folder with all results and analysis.

## Files

- `grid_search_agent.py` - Main implementation (BFS, DFS, UCS)
- `test_grid_search.py` - Test suite
- `run_experiments.py` - Experiment runner
- `demo_comparison.py` - Quick comparison demo