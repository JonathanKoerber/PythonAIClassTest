# Breadth-First Search Execution Flow

## Example: Simple Connected Graph

### Graph Structure
```
    A
   / \
  B   C
 / \   \
D   E - F
```

**Adjacency List:**
```python
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}
```

### Step-by-Step Execution: `breadth_first_search(graph, 'A')`

#### Initialization
```python
visited = {'A'}          # Start node marked as visited
queue = deque(['A'])     # Start node in queue
result = []              # Empty result list
```

---

#### Iteration 1
**Before:**
- `queue = ['A']`
- `visited = {'A'}`
- `result = []`

**Actions:**
1. `node = queue.popleft()` → `node = 'A'`
2. `result.append('A')` → `result = ['A']`
3. Check neighbors of 'A': `['B', 'C']`
   - **'B'** not in visited → add to visited `{'A', 'B'}` → add to queue
   - **'C'** not in visited → add to visited `{'A', 'B', 'C'}` → add to queue

**After:**
- `queue = ['B', 'C']`
- `visited = {'A', 'B', 'C'}`
- `result = ['A']`

---

#### Iteration 2
**Before:**
- `queue = ['B', 'C']`
- `visited = {'A', 'B', 'C'}`
- `result = ['A']`

**Actions:**
1. `node = queue.popleft()` → `node = 'B'`
2. `result.append('B')` → `result = ['A', 'B']`
3. Check neighbors of 'B': `['A', 'D', 'E']`
   - **'A'** already in visited → skip
   - **'D'** not in visited → add to visited `{'A', 'B', 'C', 'D'}` → add to queue
   - **'E'** not in visited → add to visited `{'A', 'B', 'C', 'D', 'E'}` → add to queue

**After:**
- `queue = ['C', 'D', 'E']`
- `visited = {'A', 'B', 'C', 'D', 'E'}`
- `result = ['A', 'B']`

---

#### Iteration 3
**Before:**
- `queue = ['C', 'D', 'E']`
- `visited = {'A', 'B', 'C', 'D', 'E'}`
- `result = ['A', 'B']`

**Actions:**
1. `node = queue.popleft()` → `node = 'C'`
2. `result.append('C')` → `result = ['A', 'B', 'C']`
3. Check neighbors of 'C': `['A', 'F']`
   - **'A'** already in visited → skip
   - **'F'** not in visited → add to visited `{'A', 'B', 'C', 'D', 'E', 'F'}` → add to queue

**After:**
- `queue = ['D', 'E', 'F']`
- `visited = {'A', 'B', 'C', 'D', 'E', 'F'}`
- `result = ['A', 'B', 'C']`

---

#### Iteration 4
**Before:**
- `queue = ['D', 'E', 'F']`
- `visited = {'A', 'B', 'C', 'D', 'E', 'F'}`
- `result = ['A', 'B', 'C']`

**Actions:**
1. `node = queue.popleft()` → `node = 'D'`
2. `result.append('D')` → `result = ['A', 'B', 'C', 'D']`
3. Check neighbors of 'D': `['B']`
   - **'B'** already in visited → skip

**After:**
- `queue = ['E', 'F']`
- `visited = {'A', 'B', 'C', 'D', 'E', 'F'}`
- `result = ['A', 'B', 'C', 'D']`

---

#### Iteration 5
**Before:**
- `queue = ['E', 'F']`
- `visited = {'A', 'B', 'C', 'D', 'E', 'F'}`
- `result = ['A', 'B', 'C', 'D']`

**Actions:**
1. `node = queue.popleft()` → `node = 'E'`
2. `result.append('E')` → `result = ['A', 'B', 'C', 'D', 'E']`
3. Check neighbors of 'E': `['B', 'F']`
   - **'B'** already in visited → skip
   - **'F'** already in visited → skip

**After:**
- `queue = ['F']`
- `visited = {'A', 'B', 'C', 'D', 'E', 'F'}`
- `result = ['A', 'B', 'C', 'D', 'E']`

---

#### Iteration 6
**Before:**
- `queue = ['F']`
- `visited = {'A', 'B', 'C', 'D', 'E', 'F'}`
- `result = ['A', 'B', 'C', 'D', 'E']`

**Actions:**
1. `node = queue.popleft()` → `node = 'F'`
2. `result.append('F')` → `result = ['A', 'B', 'C', 'D', 'E', 'F']`
3. Check neighbors of 'F': `['C', 'E']`
   - **'C'** already in visited → skip
   - **'E'** already in visited → skip

**After:**
- `queue = []` (empty)
- `visited = {'A', 'B', 'C', 'D', 'E', 'F'}`
- `result = ['A', 'B', 'C', 'D', 'E', 'F']`

---

#### Termination
- `queue` is empty → exit while loop
- **Return:** `['A', 'B', 'C', 'D', 'E', 'F']`

---

## Key Observations

1. **Level-by-level traversal:** BFS visits nodes in order of their distance from the start:
   - Level 0: A
   - Level 1: B, C
   - Level 2: D, E, F

2. **Queue behavior:** FIFO ensures we process all nodes at distance $d$ before any node at distance $d+1$

3. **Visited set:** Prevents revisiting nodes and infinite loops in cyclic graphs

4. **Time complexity:** $O(V + E)$ where $V$ = vertices, $E$ = edges
   - Each node visited once
   - Each edge examined once

5. **Space complexity:** $O(V)$ for the queue, visited set, and result list
