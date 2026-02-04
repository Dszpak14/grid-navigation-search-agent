"""
Experiment Runner for Grid Navigation Search Agent
Runs experiments across multiple grid sizes and seeds for analysis.
"""

import json
import os
from grid_search_agent import run_search
import statistics
import time


def run_experiments(grid_sizes, seeds, output_dir='experiments'):
    """
    Run experiments across multiple grid sizes and seeds.
    
    Args:
        grid_sizes: List of (m, n) tuples
        seeds: List of random seeds
        output_dir: Directory to save results
    """
    # Create output directory
    os.makedirs(output_dir, exist_ok=True)
    
    all_results = []
    total_runs = len(grid_sizes) * len(seeds) * 3  # 3 algorithms
    current_run = 0
    
    print(f"\n{'='*70}")
    print(f"RUNNING EXPERIMENTS")
    print(f"{'='*70}")
    print(f"Grid sizes: {grid_sizes}")
    print(f"Seeds: {seeds}")
    print(f"Total runs: {total_runs}")
    print(f"{'='*70}\n")
    
    start_time = time.time()
    
    for m, n in grid_sizes:
        print(f"\n{'='*70}")
        print(f"Grid Size: {m} x {n}")
        print(f"{'='*70}\n")
        
        for seed in seeds:
            print(f"Seed {seed}:")
            
            # Use corners as start and goal for consistency
            start = (0, 0)
            goal = (m-1, n-1)
            min_cost = 1.0
            max_cost = 10.0
            
            # Run each algorithm
            for algorithm in ['bfs', 'dfs', 'ucs']:
                current_run += 1
                print(f"  [{current_run}/{total_runs}] Running {algorithm.upper()}...", end=' ')
                
                result = run_search(m, n, start, goal, min_cost, max_cost, 
                                  seed, algorithm)
                
                all_results.append(result)
                
                # Save individual result
                filename = f"{output_dir}/result_{algorithm}_m{m}_n{n}_seed{seed}.json"
                with open(filename, 'w') as f:
                    json.dump(result, f, indent=2)
                
                print(f"✓ (steps={result['steps']}, cost={result['total_cost']:.2f}, "
                      f"time={result['runtime_ms']:.2f}ms)")
    
    elapsed_time = time.time() - start_time
    
    # Save all results
    with open(f"{output_dir}/all_results.json", 'w') as f:
        json.dump(all_results, f, indent=2)
    
    print(f"\n{'='*70}")
    print(f"EXPERIMENTS COMPLETE")
    print(f"{'='*70}")
    print(f"Total time: {elapsed_time:.2f} seconds")
    print(f"Results saved to {output_dir}/")
    print(f"{'='*70}\n")
    
    return all_results


def analyze_results(results, output_file='analysis_summary.txt'):
    """
    Analyze and summarize experimental results.
    
    Args:
        results: List of result dictionaries
        output_file: File to save analysis summary
    """
    # Group results by grid size and algorithm
    grouped = {}
    
    for result in results:
        grid_key = f"{result['m']}x{result['n']}"
        algo = result['algorithm']
        
        if grid_key not in grouped:
            grouped[grid_key] = {'bfs': [], 'dfs': [], 'ucs': []}
        
        grouped[grid_key][algo].append(result)
    
    # Open output file
    with open(output_file, 'w') as f:
        f.write("="*80 + "\n")
        f.write("EXPERIMENTAL RESULTS ANALYSIS\n")
        f.write("="*80 + "\n\n")
        
        # Analyze each grid size
        for grid_key in sorted(grouped.keys()):
            f.write(f"\n{'='*80}\n")
            f.write(f"Grid Size: {grid_key}\n")
            f.write(f"{'='*80}\n\n")
            
            for algo in ['bfs', 'dfs', 'ucs']:
                algo_results = grouped[grid_key][algo]
                
                if not algo_results:
                    continue
                
                f.write(f"{algo.upper()} Results:\n")
                f.write("-" * 80 + "\n")
                
                # Compute statistics
                steps = [r['steps'] for r in algo_results]
                costs = [r['total_cost'] for r in algo_results]
                expanded = [r['expanded_states'] for r in algo_results]
                max_frontier = [r['max_frontier_size'] for r in algo_results]
                runtimes = [r['runtime_ms'] for r in algo_results]
                
                f.write(f"  Steps (path length):\n")
                f.write(f"    Mean: {statistics.mean(steps):.2f}\n")
                f.write(f"    Min:  {min(steps)}\n")
                f.write(f"    Max:  {max(steps)}\n")
                f.write(f"    Std:  {statistics.stdev(steps) if len(steps) > 1 else 0:.2f}\n\n")
                
                f.write(f"  Total Cost:\n")
                f.write(f"    Mean: {statistics.mean(costs):.4f}\n")
                f.write(f"    Min:  {min(costs):.4f}\n")
                f.write(f"    Max:  {max(costs):.4f}\n")
                f.write(f"    Std:  {statistics.stdev(costs) if len(costs) > 1 else 0:.4f}\n\n")
                
                f.write(f"  Expanded States:\n")
                f.write(f"    Mean: {statistics.mean(expanded):.2f}\n")
                f.write(f"    Min:  {min(expanded)}\n")
                f.write(f"    Max:  {max(expanded)}\n")
                f.write(f"    Std:  {statistics.stdev(expanded) if len(expanded) > 1 else 0:.2f}\n\n")
                
                f.write(f"  Max Frontier Size:\n")
                f.write(f"    Mean: {statistics.mean(max_frontier):.2f}\n")
                f.write(f"    Min:  {min(max_frontier)}\n")
                f.write(f"    Max:  {max(max_frontier)}\n")
                f.write(f"    Std:  {statistics.stdev(max_frontier) if len(max_frontier) > 1 else 0:.2f}\n\n")
                
                f.write(f"  Runtime (ms):\n")
                f.write(f"    Mean: {statistics.mean(runtimes):.4f}\n")
                f.write(f"    Min:  {min(runtimes):.4f}\n")
                f.write(f"    Max:  {max(runtimes):.4f}\n")
                f.write(f"    Std:  {statistics.stdev(runtimes) if len(runtimes) > 1 else 0:.4f}\n\n")
            
            # Comparison across algorithms
            f.write("\nAlgorithm Comparison:\n")
            f.write("-" * 80 + "\n")
            
            bfs_costs = [r['total_cost'] for r in grouped[grid_key]['bfs']]
            dfs_costs = [r['total_cost'] for r in grouped[grid_key]['dfs']]
            ucs_costs = [r['total_cost'] for r in grouped[grid_key]['ucs']]
            
            f.write(f"  Average Total Cost:\n")
            f.write(f"    BFS: {statistics.mean(bfs_costs):.4f}\n")
            f.write(f"    DFS: {statistics.mean(dfs_costs):.4f}\n")
            f.write(f"    UCS: {statistics.mean(ucs_costs):.4f}\n\n")
            
            bfs_steps = [r['steps'] for r in grouped[grid_key]['bfs']]
            dfs_steps = [r['steps'] for r in grouped[grid_key]['dfs']]
            ucs_steps = [r['steps'] for r in grouped[grid_key]['ucs']]
            
            f.write(f"  Average Steps:\n")
            f.write(f"    BFS: {statistics.mean(bfs_steps):.2f}\n")
            f.write(f"    DFS: {statistics.mean(dfs_steps):.2f}\n")
            f.write(f"    UCS: {statistics.mean(ucs_steps):.2f}\n\n")
    
    print(f"\nAnalysis summary saved to {output_file}")


def find_example_case(results):
    """
    Find a concrete example where BFS has fewer steps but higher cost than UCS.
    """
    print("\n" + "="*80)
    print("FINDING EXAMPLE CASE: BFS fewer steps, UCS lower cost")
    print("="*80 + "\n")
    
    # Group by grid and seed
    cases = {}
    for result in results:
        key = (result['m'], result['n'], result['seed'])
        if key not in cases:
            cases[key] = {}
        cases[key][result['algorithm']] = result
    
    # Find cases where BFS has fewer steps but UCS has lower cost
    examples = []
    for key, algos in cases.items():
        if 'bfs' in algos and 'ucs' in algos:
            bfs = algos['bfs']
            ucs = algos['ucs']
            
            if bfs['steps'] < ucs['steps'] and bfs['total_cost'] > ucs['total_cost']:
                examples.append({
                    'grid': f"{key[0]}x{key[1]}",
                    'seed': key[2],
                    'bfs_steps': bfs['steps'],
                    'bfs_cost': bfs['total_cost'],
                    'ucs_steps': ucs['steps'],
                    'ucs_cost': ucs['total_cost'],
                    'bfs_result': bfs,
                    'ucs_result': ucs
                })
    
    if examples:
        # Take the first example
        example = examples[0]
        
        print(f"Found Example:")
        print(f"  Grid: {example['grid']}, Seed: {example['seed']}")
        print(f"\n  BFS:")
        print(f"    Steps: {example['bfs_steps']}")
        print(f"    Total Cost: {example['bfs_cost']:.4f}")
        print(f"    Path: {' -> '.join(map(str, example['bfs_result']['path'][:5]))}...")
        
        print(f"\n  UCS:")
        print(f"    Steps: {example['ucs_steps']}")
        print(f"    Total Cost: {example['ucs_cost']:.4f}")
        print(f"    Path: {' -> '.join(map(str, example['ucs_result']['path'][:5]))}...")
        
        print(f"\n  Analysis:")
        print(f"    BFS found a path with {example['bfs_steps']} steps but cost {example['bfs_cost']:.4f}")
        print(f"    UCS found a path with {example['ucs_steps']} steps but cost {example['ucs_cost']:.4f}")
        print(f"    UCS took {example['ucs_steps'] - example['bfs_steps']} more steps but saved "
              f"{example['bfs_cost'] - example['ucs_cost']:.4f} in cost")
        
        # Save detailed example
        with open('example_case.json', 'w') as f:
            json.dump({
                'description': 'Example where BFS has fewer steps but UCS has lower cost',
                'bfs': example['bfs_result'],
                'ucs': example['ucs_result']
            }, f, indent=2)
        
        print(f"\n  Detailed example saved to example_case.json")
        print("="*80 + "\n")
        
        return example
    else:
        print("No clear example found in this dataset.")
        print("="*80 + "\n")
        return None


if __name__ == "__main__":
    # Define experimental parameters
    grid_sizes = [
        (10, 10),
        (25, 25),
        (50, 50)
    ]
    
    seeds = [1, 10, 42, 100, 123, 256, 512, 777, 1000, 2024]
    
    # Run experiments
    results = run_experiments(grid_sizes, seeds)
    
    # Analyze results
    analyze_results(results)
    
    # Find example case
    find_example_case(results)
    
    print("\n✓ All experiments and analysis complete!")
