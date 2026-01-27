# PythonAIClassTest

## Data Flow

### Contact Workflow (hos02.py)
```mermaid
flowchart TD
    A[Start main()] --> B[Init contacts = {}]
    B --> C[add_contact: "John Doe", "123-456-7890"]
    C --> D[add_contact: "Jane Doe", "987-654-3210"]
    D --> E[display_contacts(contacts)]
    E --> F[search_contact(contacts, "John Doe")]
    F --> G[display_message(message)]
    G --> H[breakpoint() - inspect contacts]
    H --> I[remove_contact(contacts, "John Doe")]
    I --> J[display_contacts(contacts)]
    J --> K[End]

    subgraph contact_book.py
    C
    D
    F
    I
    end

    subgraph display.py
    E
    G
    J
    end
```

- Contacts store: dictionary mapping names → phone numbers.
- `add_contact`/`remove_contact`: mutate and return `contacts`.
- `search_contact`: returns a message string; `display_message` prints it.
- Breakpoint lets you inspect `contacts` before removal.

### Breadth-First Search (breath_first_search.py)
```mermaid
flowchart LR
    S[Start BFS(graph, start)] --> V[visited = {start}]
    V --> Q[queue = deque([start])]
    Q --> R[result = []]
    R --> L{queue not empty?}
    L -- Yes --> P[node = queue.popleft()]
    P --> A[result.append(node)]
    A --> N[for neighbor in graph[node]]
    N --> C{neighbor not in visited?}
    C -- Yes --> U[visited.add(neighbor)] --> QA[queue.append(neighbor)] --> L
    C -- No --> L
    L -- No --> E[return result]
```

- Queue manages frontier; visited prevents revisits; result records order.
- Uses standard library `collections.deque` for O(1) pops from the left.
