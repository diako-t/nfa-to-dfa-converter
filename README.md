# NFA to DFA Converter (Automata Theory)

A Python implementation of the **Subset Construction Algorithm** (Powerset Construction) that converts a Non-Deterministic Finite Automaton (NFA) into an equivalent Deterministic Finite Automaton (DFA).

## 📌 Features
- **Subset Construction Algorithm:** Dynamically maps NFA state combinations into distinct DFA frozensets.
- **Dead State Handling:** Explicitly creates and manages trap/dead states for missing transition routes.
- **Queue-Based Traversal:** Utilizes `collections.deque` for efficient Breadth-First Search (BFS) discovery of reachable states.
- **Immutable State Tracking:** Uses `frozenset` data structures to ensure dictionary hashability for state tuples.

## 🚀 How to Run

1. Clone the repository:
   ```bash
   git clone [https://github.com/diako-t/nfa-to-dfa-converter.git]
   cd nfa-to-dfa-converter
2. Run the converter:
   python main.py