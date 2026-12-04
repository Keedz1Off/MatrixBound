"""A fictional ingredient catalog used to teach an observable invariant."""
from dataclasses import dataclass
from typing import Mapping, Sequence


@dataclass(frozen=True)
class Observation:
    accepted: bool
    outcome: str
    leaf_ingredients: tuple[str, ...]
    prohibited: tuple[str, ...]
    unresolved: tuple[str, ...]


CATALOG = {
    "bun": (), "patty": (), "lettuce": (), "tomato": (), "vinegar": (),
    "ketchup": ("tomato", "vinegar"),
}


def inspect_recipe(recipe: Sequence[str], catalog: Mapping[str, Sequence[str]],
                   forbidden: frozenset[str] = frozenset({"tomato"})) -> Observation:
    """Expand components; unknown or cyclic composition never receives approval.

    Empty tuples denote known leaf ingredients in this toy model. The traversal
    uses the current branch for cycle detection, so shared ingredients are valid.
    Size/depth bounds keep malformed example catalogs from growing unbounded.
    """
    leaves: set[str] = set()
    blocked: set[str] = set()
    unresolved: set[str] = set()
    visited = 0

    def visit(name: str, ancestors: frozenset[str]) -> None:
        nonlocal visited
        visited += 1
        if visited > 1000 or len(ancestors) >= 32:
            unresolved.add("catalog_limit")
            return
        if type(name) is not str:
            unresolved.add("invalid_ingredient")
            return
        if name in forbidden:
            blocked.add(name)
        if name in ancestors:
            unresolved.add("cycle:" + name)
            return
        if name not in catalog:
            unresolved.add("unknown:" + name)
            return
        components = catalog[name]
        if not isinstance(components, (tuple, list)):
            unresolved.add("invalid_definition:" + name)
            return
        if not components:
            leaves.add(name)
        else:
            for component in components:
                visit(component, ancestors | {name})

    if not isinstance(recipe, (list, tuple)) or not recipe:
        unresolved.add("invalid_recipe")
    else:
        for item in recipe:
            visit(item, frozenset())
    outcome = "violation" if blocked else "inconclusive" if unresolved else "clear"
    return Observation(not blocked and not unresolved, outcome,
                       tuple(sorted(leaves)), tuple(sorted(blocked)), tuple(sorted(unresolved)))


def naive_top_level_check(recipe: Sequence[str]) -> bool:
    """Deliberately incomplete calibration: misses tomato inside ketchup."""
    return "tomato" not in recipe
