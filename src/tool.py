from typing import Any, Dict, List, Set, Tuple

def solve(value: Dict[str, List[str]]) -> Dict[str, Any]:
    """
    Groups build targets into parallel execution waves.
    Identifies blocked targets (cycles) and missing prerequisites.
    """
    targets = set(value.keys())
    deps = {k: set(v) for k, v in value.items()}
    
    # Identify missing prerequisites
    missing = sorted({p for v in deps.values() for p in v if p not in targets})
    
    # Identify blocked: targets involved in or depending on a cycle
    # Using Tarjan's or simple iterative removal to find non-blocked
    remaining = set(targets)
    waves = []
    
    while remaining:
        # Find targets whose prerequisites are all satisfied (and not missing)
        # Note: 'satisfied' means they were in a previous wave.
        # Targets with missing deps can never be built.
        current_wave = []
        for t in sorted(list(remaining)):
            prereqs = deps[t]
            if not (prereqs - (targets - remaining)):
                # If any prereq is missing, it's permanently blocked
                if not prereqs.issubset(targets):
                    continue
                current_wave.append(t)
        
        if not current_wave:
            break
            
        waves.append(sorted(current_wave))
        remaining -= set(current_wave)
        
    # Blocked = everything remaining, plus anything that transitively depends on them
    blocked_set = set(remaining)
    changed = True
    while changed:
        changed = False
        for t in targets:
            if t not in blocked_set and not deps[t].isdisjoint(blocked_set):
                blocked_set.add(t)
                changed = True
                
    return {
        "waves": waves,
        "blocked": sorted(list(blocked_set)),
        "missing": missing
    }
