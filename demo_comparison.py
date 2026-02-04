

from grid_search_agent import run_search, print_result
import json


def compare_algorithms():
   
    m, n = 10, 10
    start = (0, 0)
    goal = (9, 9)
    min_cost = 1.0
    max_cost = 10.0
    seed = 42
    
    print("\n" + "="*80)
    print("ALGORITHM COMPARISON DEMO")
    print("="*80)
    print(f"\nConfiguration:")
    print(f"  Grid: {m} × {n}")
    print(f"  Start: {start}")
    print(f"  Goal: {goal}")
    print(f"  Cost Range: [{min_cost}, {max_cost}]")
    print(f"  Seed: {seed}")
    print("="*80 + "\n")
    
    
    results = {}
    for algorithm in ['bfs', 'dfs', 'ucs']:
        result = run_search(m, n, start, goal, min_cost, max_cost, seed, algorithm)
        results[algorithm] = result
        print_result(result)
    
   
    print("\n" + "="*80)
    print("COMPARISON TABLE")
    print("="*80 + "\n")
    
    print(f"{'Metric':<25} {'BFS':<15} {'DFS':<15} {'UCS':<15}")
    print("-" * 80)
    
    metrics = [
        ('Steps', 'steps', ''),
        ('Total Cost', 'total_cost', '.4f'),
        ('Expanded States', 'expanded_states', ''),
        ('Generated Nodes', 'generated_nodes', ''),
        ('Max Frontier Size', 'max_frontier_size', ''),
        ('Runtime (ms)', 'runtime_ms', '.4f')
    ]
    
    for name, key, fmt in metrics:
        bfs_val = results['bfs'][key]
        dfs_val = results['dfs'][key]
        ucs_val = results['ucs'][key]
        
        if fmt:
            print(f"{name:<25} {bfs_val:<15{fmt}} {dfs_val:<15{fmt}} {ucs_val:<15{fmt}}")
        else:
            print(f"{name:<25} {bfs_val:<15} {dfs_val:<15} {ucs_val:<15}")
    
    print("="*80 + "\n")
    
    
    print("="*80)
    print("ANALYSIS")
    print("="*80 + "\n")
    
    print("BFS (Breadth-First Search):")
    print(f"  • Found a path with {results['bfs']['steps']} steps")
    print(f"  • Total cost: {results['bfs']['total_cost']:.4f}")
    print(f"  • Expanded {results['bfs']['expanded_states']} states")
    print(f"  • BFS ignores edge costs, so it finds the shortest path in steps")
    print(f"  • However, this may not be the lowest-cost path\n")
    
    print("DFS (Depth-First Search):")
    print(f"  • Found a path with {results['dfs']['steps']} steps")
    print(f"  • Total cost: {results['dfs']['total_cost']:.4f}")
    print(f"  • Expanded {results['dfs']['expanded_states']} states")
    print(f"  • DFS explores deeply, which can lead to very long paths")
    print(f"  • No optimality guarantees - path length and cost are unpredictable\n")
    
    print("UCS (Uniform Cost Search):")
    print(f"  • Found a path with {results['ucs']['steps']} steps")
    print(f"  • Total cost: {results['ucs']['total_cost']:.4f}")
    print(f"  • Expanded {results['ucs']['expanded_states']} states")
    print(f"  • UCS considers edge costs, finding the lowest-cost path")
    print(f"  • May take more steps than BFS, but guarantees minimum total cost\n")
    
    
    if results['bfs']['steps'] <= results['ucs']['steps'] and \
       results['bfs']['total_cost'] > results['ucs']['total_cost']:
        print("KEY OBSERVATION:")
        print(f"  BFS found a path with {results['bfs']['steps']} steps but cost {results['bfs']['total_cost']:.4f}")
        print(f"  UCS found a path with {results['ucs']['steps']} steps but cost {results['ucs']['total_cost']:.4f}")
        
        cost_savings = results['bfs']['total_cost'] - results['ucs']['total_cost']
        step_difference = results['ucs']['steps'] - results['bfs']['steps']
        
        if step_difference > 0:
            print(f"  UCS took {step_difference} more step(s) but saved {cost_savings:.4f} in cost")
        else:
            print(f"  UCS found same or better path AND saved {cost_savings:.4f} in cost!")
    
    print("\n" + "="*80 + "\n")
    
    
    comparison = {
        'configuration': {
            'm': m, 'n': n,
            'start': start, 'goal': goal,
            'min_cost': min_cost, 'max_cost': max_cost,
            'seed': seed
        },
        'results': results
    }
    
    with open('algorithm_comparison.json', 'w') as f:
        json.dump(comparison, f, indent=2)
    
    print("Comparison saved to algorithm_comparison.json\n")


if __name__ == "__main__":
    compare_algorithms()
