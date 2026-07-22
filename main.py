from collections import deque

def nfa_to_dfa(states, alphabet, transitions, start_state, final_state, landa):
    queue = deque()
    dfa_states = set()
    dfa_transitions = dict()
    dfa_final_state = set()
    
    start = frozenset([start_state])
    queue.append(start)
    dfa_states.add(start)
    if (start_state in final_state) or (landa == 'accept'):
        dfa_final_state.add(start)
        
        
    while queue:
        current = queue.popleft()
        
        for symbol in sorted(alphabet):
            next_state = set()
            
            for c in current:
                next_state.update(transitions.get((c, symbol), []))
            next_state = frozenset(next_state)
            
            if not next_state:
                dead = frozenset(['dead'])
                next_state = dead
                dfa_states.add(dead)
                dfa_transitions[(current,symbol)] = next_state
                
                for symb in alphabet:
                    dfa_transitions[(next_state, symb)] = next_state
                    
            elif next_state not in dfa_states:
                dfa_states.add(next_state)
                queue.append(next_state)
                
                for n in next_state:
                    if n in final_state:
                        dfa_final_state.add(next_state)
                        
            dfa_transitions[(current,symbol)]= next_state
            
    
    result = {'dfa_states' : dfa_states,
              'dfa_start_state' : {start_state},
              'dfa_final_states' : dfa_final_state,
              'dfa_transitions' : dfa_transitions
              }
    return result


states = {'q0', 'q1', 'q2'}
alphabet = {'0', '1'}
start_state = 'q0'
final_states = {'q1'}
landa = 'accept'

transitions = {
    ('q0', '0'): ['q0','q1', 'q2'],
    ('q0', '1'): ['q1', 'q2'],
    ('q1', '0'): ['q0','q1', 'q2'],
    ('q1', '1'): ['q1', 'q2'],
    ('q2', '1'): ['q2'],
    ('q2', '2'): ['q2']
}

dfa = nfa_to_dfa(states, alphabet, transitions, start_state, final_states, landa)

print("\n=== DFA States ===:\n")
for s in dfa['dfa_states']:
    print(set(s))
    
print(f"\n=== Start State ===\n{dfa['dfa_start_state']}")

print("\n=== Final States ===\n")
for f in dfa['dfa_final_states']:
    print(set(f))

print("\n=== DFA Transitions ===\n")
for (s1, symb), s2 in dfa['dfa_transitions'].items():
    print(f"{set(s1)} -- {symb} --> {set(s2)}")