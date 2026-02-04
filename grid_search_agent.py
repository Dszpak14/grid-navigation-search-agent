

import random
import json
import time
from collections import deque
from typing import Tuple, List, Dict, Optional, Set
import heapq


class GridWorld:
    
    
    def __init__(self, m: int, n: int, min_cost: float, max_cost: float, seed: int):
        
        self.m = m
        self.n = n
        self.min_cost = min_cost
        self.max_cost = max_cost
        self.seed = seed
        
        
        random.seed(seed)
        
        
        self.costs = {}
        self._generate_costs()
    
    def _generate_costs(self):
        
        actions = ['UP', 'DOWN', 'LEFT', 'RIGHT']
        
        for row in range(self.m):
            for col in range(self.n):
                state = (row, col)
                for action in actions:
                    next_state = self._apply_action(state, action)
                    if next_state is not None:
                        # Random cost for this directed edge
                        cost = random.uniform(self.min_cost, self.max_cost)
                        self.costs[(state, action)] = cost
    
    def _apply_action(self, state: Tuple[int, int], action: str) -> Optional[Tuple[int, int]]:
        


        row, col = state
        
        if action == 'UP':
            new_state = (row - 1, col)
        elif action == 'DOWN':
            new_state = (row + 1, col)
        elif action == 'LEFT':
            new_state = (row, col - 1)
        elif action == 'RIGHT':
            new_state = (row, col + 1)
        else:
            return None
        
        
        new_row, new_col = new_state
        if 0 <= new_row < self.m and 0 <= new_col < self.n:
            return new_state
        return None
    
    def successors(self, state: Tuple[int, int]) -> List[Tuple[str, Tuple[int, int], float]]:
      
        
        actions = ['UP', 'DOWN', 'LEFT', 'RIGHT']
        succs = []
        
        for action in actions:
            next_state = self._apply_action(state, action)
            if next_state is not None:
                cost = self.costs[(state, action)]
                succs.append((action, next_state, cost))
        
        return succs
    
    def is_goal(self, state: Tuple[int, int], goal: Tuple[int, int]) -> bool:
        
        return state == goal


class SearchAgent:
    
    
    def __init__(self, grid: GridWorld):
        self.grid = grid
        self.metrics = {
            'expanded_states': 0,
            'generated_nodes': 0,
            'max_frontier_size': 0
        }
    
    def _reset_metrics(self):
        
        self.metrics = {
            'expanded_states': 0,
            'generated_nodes': 0,
            'max_frontier_size': 0
        }
    
    def bfs(self, start: Tuple[int, int], goal: Tuple[int, int]) -> Dict:
        
        self._reset_metrics()
        start_time = time.time()
        
        
        frontier = deque([(start, [], 0)])
        explored = set()
        
        self.metrics['generated_nodes'] = 1
        
        while frontier:
           
            self.metrics['max_frontier_size'] = max(
                self.metrics['max_frontier_size'], 
                len(frontier)
            )
            
            
            state, path, cost = frontier.popleft()
            
           
            if self.grid.is_goal(state, goal):
                runtime_ms = (time.time() - start_time) * 1000
                return self._build_result('bfs', start, goal, state, path, cost, 
                                         runtime_ms, 'success')
            
            
            if state not in explored:
                explored.add(state)
                self.metrics['expanded_states'] += 1
                
                
                for action, next_state, step_cost in self.grid.successors(state):
                    if next_state not in explored:
                        new_path = path + [action]
                        new_cost = cost + step_cost
                        frontier.append((next_state, new_path, new_cost))
                        self.metrics['generated_nodes'] += 1
        
        
        runtime_ms = (time.time() - start_time) * 1000
        return self._build_result('bfs', start, goal, None, [], 0, 
                                 runtime_ms, 'failure')
    
    def dfs(self, start: Tuple[int, int], goal: Tuple[int, int]) -> Dict:
        
        self._reset_metrics()
        start_time = time.time()
        
        
        frontier = [(start, [], 0)]
        explored = set()
        
        self.metrics['generated_nodes'] = 1
        
        while frontier:
            
            self.metrics['max_frontier_size'] = max(
                self.metrics['max_frontier_size'], 
                len(frontier)
            )
            
            # Remove node from frontier (LIFO for DFS)
            state, path, cost = frontier.pop()
            
            # Goal test
            if self.grid.is_goal(state, goal):
                runtime_ms = (time.time() - start_time) * 1000
                return self._build_result('dfs', start, goal, state, path, cost, 
                                         runtime_ms, 'success')
            
            if state not in explored:
                explored.add(state)
                self.metrics['expanded_states'] += 1
                
                # Expand node
                for action, next_state, step_cost in self.grid.successors(state):
                    if next_state not in explored:
                        new_path = path + [action]
                        new_cost = cost + step_cost
                        frontier.append((next_state, new_path, new_cost))
                        self.metrics['generated_nodes'] += 1
        
        
        runtime_ms = (time.time() - start_time) * 1000
        return self._build_result('dfs', start, goal, None, [], 0, 
                                 runtime_ms, 'failure')
    
    def ucs(self, start: Tuple[int, int], goal: Tuple[int, int]) -> Dict:
        
        self._reset_metrics()
        start_time = time.time()
        
       
        counter = 0
        frontier = [(0, counter, start, [], 0)]
        
        
        best_cost = {start: 0}
        
        self.metrics['generated_nodes'] = 1
        
        while frontier:
            
            self.metrics['max_frontier_size'] = max(
                self.metrics['max_frontier_size'], 
                len(frontier)
            )
            
            
            _, _, state, path, cost = heapq.heappop(frontier)
            
           
            if self.grid.is_goal(state, goal):
                runtime_ms = (time.time() - start_time) * 1000
                return self._build_result('ucs', start, goal, state, path, cost, 
                                         runtime_ms, 'success')
            
           
            if cost == best_cost.get(state, float('inf')):
                self.metrics['expanded_states'] += 1
                
                # Expand node
                for action, next_state, step_cost in self.grid.successors(state):
                    new_cost = cost + step_cost
                    
                    
                    if new_cost < best_cost.get(next_state, float('inf')):
                        best_cost[next_state] = new_cost
                        new_path = path + [action]
                        counter += 1
                        heapq.heappush(frontier, 
                                     (new_cost, counter, next_state, new_path, new_cost))
                        self.metrics['generated_nodes'] += 1
        
        
        runtime_ms = (time.time() - start_time) * 1000
        return self._build_result('ucs', start, goal, None, [], 0, 
                                 runtime_ms, 'failure')
    
    def _build_result(self, algorithm: str, start: Tuple[int, int], 
                     goal: Tuple[int, int], final_state: Optional[Tuple[int, int]],
                     path: List[str], total_cost: float, runtime_ms: float, 
                     status: str) -> Dict:
       
        state_path = [start]
        current = start
        for action in path:
            next_state = self.grid._apply_action(current, action)
            state_path.append(next_state)
            current = next_state
        
        return {
            'algorithm': algorithm,
            'm': self.grid.m,
            'n': self.grid.n,
            'start': start,
            'goal': goal,
            'min_cost': self.grid.min_cost,
            'max_cost': self.grid.max_cost,
            'seed': self.grid.seed,
            'path': state_path,
            'actions': path,
            'steps': len(path),
            'total_cost': round(total_cost, 4),
            'expanded_states': self.metrics['expanded_states'],
            'generated_nodes': self.metrics['generated_nodes'],
            'max_frontier_size': self.metrics['max_frontier_size'],
            'runtime_ms': round(runtime_ms, 4),
            'status': status
        }


def run_search(m: int, n: int, start: Tuple[int, int], goal: Tuple[int, int],
               min_cost: float, max_cost: float, seed: int, algorithm: str) -> Dict:
    
    grid = GridWorld(m, n, min_cost, max_cost, seed)
    
    # Create agent
    agent = SearchAgent(grid)
    
    # Run appropriate algorithm
    if algorithm.lower() == 'bfs':
        result = agent.bfs(start, goal)
    elif algorithm.lower() == 'dfs':
        result = agent.dfs(start, goal)
    elif algorithm.lower() == 'ucs':
        result = agent.ucs(start, goal)
    else:
        raise ValueError(f"Unknown algorithm: {algorithm}")
    
    return result


def print_result(result: Dict):
    
    print("\n" + "="*60)
    print(f"Algorithm: {result['algorithm'].upper()}")
    print("="*60)
    print(f"Grid Size: {result['m']} x {result['n']}")
    print(f"Start: {result['start']}")
    print(f"Goal: {result['goal']}")
    print(f"Cost Range: [{result['min_cost']}, {result['max_cost']}]")
    print(f"Seed: {result['seed']}")
    print("-"*60)
    print(f"Status: {result['status'].upper()}")
    
    if result['status'] == 'success':
        print(f"Steps: {result['steps']}")
        print(f"Total Cost: {result['total_cost']:.4f}")
        print(f"Path: {' -> '.join(map(str, result['path']))}")
        print(f"Actions: {' -> '.join(result['actions']) if result['actions'] else 'None'}")
    
    print("-"*60)
    print(f"Expanded States: {result['expanded_states']}")
    print(f"Generated Nodes: {result['generated_nodes']}")
    print(f"Max Frontier Size: {result['max_frontier_size']}")
    print(f"Runtime: {result['runtime_ms']:.4f} ms")
    print("="*60 + "\n")


def save_result(result: Dict, filename: str):
    
    with open(filename, 'w') as f:
        json.dump(result, f, indent=2)
    print(f"Result saved to {filename}")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Grid Navigation Search Agent')
    parser.add_argument('-m', type=int, required=True, help='Number of rows')
    parser.add_argument('-n', type=int, required=True, help='Number of columns')
    parser.add_argument('--start', type=str, required=True, 
                       help='Start position as "row,col"')
    parser.add_argument('--goal', type=str, required=True, 
                       help='Goal position as "row,col"')
    parser.add_argument('--min-cost', type=float, required=True, 
                       help='Minimum move cost')
    parser.add_argument('--max-cost', type=float, required=True, 
                       help='Maximum move cost')
    parser.add_argument('--seed', type=int, required=True, 
                       help='Random seed')
    parser.add_argument('--algorithm', type=str, required=True, 
                       choices=['bfs', 'dfs', 'ucs'],
                       help='Search algorithm to use')
    parser.add_argument('--output', type=str, 
                       help='Output JSON filename (optional)')
    
    args = parser.parse_args()
    
    
    start = tuple(map(int, args.start.split(',')))
    goal = tuple(map(int, args.goal.split(',')))
    
    
    result = run_search(args.m, args.n, start, goal, 
                       args.min_cost, args.max_cost, 
                       args.seed, args.algorithm)
    
    
    print_result(result)
    
    
    if args.output:
        save_result(result, args.output)
    else:
        
        filename = f"result_{args.algorithm}_m{args.m}_n{args.n}_seed{args.seed}.json"
        save_result(result, filename)
