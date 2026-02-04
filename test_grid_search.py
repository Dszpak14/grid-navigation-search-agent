"""
Test Suite for Grid Navigation Search Agent
Tests BFS, DFS, and UCS implementations.
"""

import sys
from grid_search_agent import GridWorld, SearchAgent, run_search


def test_path_validity(result, start, goal):
    """
    Test that the returned path starts at S and ends at G.
    """
    print(f"Testing path validity for {result['algorithm'].upper()}...")
    
    if result['status'] == 'failure':
        print("  ⚠ Search failed - skipping path validity test")
        return False
    
    path = result['path']
    
    # Check path starts at start
    assert path[0] == start, f"Path should start at {start}, but starts at {path[0]}"
    print(f"  ✓ Path starts at {start}")
    
    # Check path ends at goal
    assert path[-1] == goal, f"Path should end at {goal}, but ends at {path[-1]}"
    print(f"  ✓ Path ends at {goal}")
    
    print(f"  ✓ Path validity test PASSED\n")
    return True


def test_moves_legality(result, m, n):
    """
    Test that every move in the path is legal (up/down/left/right and stays in bounds).
    """
    print(f"Testing move legality for {result['algorithm'].upper()}...")
    
    if result['status'] == 'failure':
        print("  ⚠ Search failed - skipping move legality test")
        return False
    
    path = result['path']
    actions = result['actions']
    
    # Check each transition
    for i in range(len(actions)):
        current_state = path[i]
        next_state = path[i + 1]
        action = actions[i]
        
        row, col = current_state
        next_row, next_col = next_state
        
        # Verify action produces correct next state
        if action == 'UP':
            expected_next = (row - 1, col)
        elif action == 'DOWN':
            expected_next = (row + 1, col)
        elif action == 'LEFT':
            expected_next = (row, col - 1)
        elif action == 'RIGHT':
            expected_next = (row, col + 1)
        else:
            raise AssertionError(f"Invalid action: {action}")
        
        assert next_state == expected_next, \
            f"Action {action} from {current_state} should lead to {expected_next}, not {next_state}"
        
        # Verify next state is in bounds
        assert 0 <= next_row < m, f"Row {next_row} out of bounds [0, {m})"
        assert 0 <= next_col < n, f"Col {next_col} out of bounds [0, {n})"
    
    print(f"  ✓ All {len(actions)} moves are legal and in bounds")
    print(f"  ✓ Move legality test PASSED\n")
    return True


def test_ucs_cost_computation(result, grid):
    """
    For UCS: recompute the total cost of the returned path and verify it matches total_cost.
    """
    print(f"Testing UCS cost computation...")
    
    if result['algorithm'] != 'ucs':
        print("  ⚠ Not a UCS result - skipping")
        return False
    
    if result['status'] == 'failure':
        print("  ⚠ Search failed - skipping cost computation test")
        return False
    
    path = result['path']
    actions = result['actions']
    reported_cost = result['total_cost']
    
    # Recompute cost
    computed_cost = 0
    for i in range(len(actions)):
        current_state = path[i]
        action = actions[i]
        
        # Get cost from grid
        cost = grid.costs[(current_state, action)]
        computed_cost += cost
    
    # Allow small floating point error (accounting for rounding to 4 decimal places)
    assert abs(computed_cost - reported_cost) < 1e-3, \
        f"Reported cost {reported_cost} doesn't match computed cost {computed_cost}"
    
    print(f"  ✓ Reported cost: {reported_cost:.4f}")
    print(f"  ✓ Computed cost: {computed_cost:.4f}")
    print(f"  ✓ Cost computation test PASSED\n")
    return True


def test_reproducibility():
    """
    Test that using the same seed produces the same results.
    """
    print("Testing reproducibility with same seed...")
    
    m, n = 5, 5
    start = (0, 0)
    goal = (4, 4)
    min_cost, max_cost = 1.0, 10.0
    seed = 42
    
    # Run BFS twice with same seed
    result1 = run_search(m, n, start, goal, min_cost, max_cost, seed, 'bfs')
    result2 = run_search(m, n, start, goal, min_cost, max_cost, seed, 'bfs')
    
    assert result1['path'] == result2['path'], "Same seed should produce same path"
    assert result1['total_cost'] == result2['total_cost'], "Same seed should produce same cost"
    
    print(f"  ✓ Both runs produced identical results")
    print(f"  ✓ Reproducibility test PASSED\n")
    return True


def test_ucs_optimality():
    """
    Test that UCS finds optimal (lowest cost) path.
    """
    print("Testing UCS optimality...")
    
    m, n = 5, 5
    start = (0, 0)
    goal = (4, 4)
    min_cost, max_cost = 1.0, 10.0
    seed = 100
    
    # Run all three algorithms
    bfs_result = run_search(m, n, start, goal, min_cost, max_cost, seed, 'bfs')
    dfs_result = run_search(m, n, start, goal, min_cost, max_cost, seed, 'dfs')
    ucs_result = run_search(m, n, start, goal, min_cost, max_cost, seed, 'ucs')
    
    # UCS should find lowest or equal cost path
    print(f"  BFS cost: {bfs_result['total_cost']:.4f}")
    print(f"  DFS cost: {dfs_result['total_cost']:.4f}")
    print(f"  UCS cost: {ucs_result['total_cost']:.4f}")
    
    assert ucs_result['total_cost'] <= bfs_result['total_cost'], \
        "UCS should find path with cost <= BFS"
    assert ucs_result['total_cost'] <= dfs_result['total_cost'], \
        "UCS should find path with cost <= DFS"
    
    print(f"  ✓ UCS found lowest-cost path")
    print(f"  ✓ UCS optimality test PASSED\n")
    return True


def run_all_tests():
    """Run all tests."""
    print("\n" + "="*70)
    print("RUNNING TEST SUITE")
    print("="*70 + "\n")
    
    # Test parameters
    m, n = 10, 10
    start = (0, 0)
    goal = (9, 9)
    min_cost, max_cost = 1.0, 5.0
    seed = 42
    
    # Create grid for cost verification
    grid = GridWorld(m, n, min_cost, max_cost, seed)
    
    test_results = []
    
    # Test each algorithm
    for algorithm in ['bfs', 'dfs', 'ucs']:
        print(f"\n{'='*70}")
        print(f"Testing {algorithm.upper()}")
        print(f"{'='*70}\n")
        
        # Run search
        result = run_search(m, n, start, goal, min_cost, max_cost, seed, algorithm)
        
        # Run tests
        test_results.append(test_path_validity(result, start, goal))
        test_results.append(test_moves_legality(result, m, n))
        
        if algorithm == 'ucs':
            test_results.append(test_ucs_cost_computation(result, grid))
    
    # Additional tests
    print(f"\n{'='*70}")
    print("Additional Tests")
    print(f"{'='*70}\n")
    
    test_results.append(test_reproducibility())
    test_results.append(test_ucs_optimality())
    
    # Summary
    print("\n" + "="*70)
    print("TEST SUMMARY")
    print("="*70)
    passed = sum(test_results)
    total = len(test_results)
    print(f"Tests Passed: {passed}/{total}")
    
    if passed == total:
        print("✓ ALL TESTS PASSED!")
    else:
        print(f"✗ {total - passed} test(s) failed")
    
    print("="*70 + "\n")
    
    return passed == total


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
