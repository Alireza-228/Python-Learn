# Algorithmic Thinking and Big-O

An algorithm is a finite, well-defined sequence of steps for solving a problem. Before coding, clarify inputs, outputs, constraints, and edge cases.

## Problem-solving process
1. Restate the problem.
2. Work through a small example by hand.
3. Identify edge cases.
4. Write pseudocode.
5. Implement the simplest correct solution.
6. Test normal, boundary, and invalid inputs.
7. Analyze time and space use.

## Big-O intuition
Big-O describes how resource use grows with input size, ignoring constants and lower-order terms.
- O(1): constant work, such as accessing a list item by index.
- O(n): one pass through n items.
- O(n²): comparing every pair in a simple nested loop.
- O(log n): repeatedly reducing a search interval, as in binary search on sorted data.

Complexity depends on the algorithm and data structure. Built-in operations may have implementation-specific costs; consult Python documentation when precision matters.

**Practice:** estimate the comparisons in linear search and in a nested loop over n items. Explain your assumptions.
