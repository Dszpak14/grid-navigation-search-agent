
python test_grid_search.py


python demo_comparison.py

BFS EX
python grid_search_agent.py -m 5 -n 5 --start "0,0" --goal "4,4" \
  --min-cost 1.0 --max-cost 5.0 --seed 42 --algorithm bfs

UCS EX
python grid_search_agent.py -m 5 -n 5 --start "0,0" --goal "4,4" \
  --min-cost 1.0 --max-cost 5.0 --seed 42 --algorithm ucs

DFS EX
python grid_search_agent.py -m 5 -n 5 --start "0,0" --goal "4,4" \
  --min-cost 1.0 --max-cost 5.0 --seed 42 --algorithm dfs


Run Full Experiments (Takes ~30-60 seconds)

python run_experiments.py

