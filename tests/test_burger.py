import importlib.util
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("burger", ROOT / "examples/burger/burger.py")
burger = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = burger
spec.loader.exec_module(burger)


class IngredientInvariantTests(unittest.TestCase):
    def test_allowed_recipe_is_accepted(self):
        observed = burger.inspect_recipe(["bun", "patty", "lettuce"], burger.CATALOG)
        self.assertTrue(observed.accepted)
        self.assertEqual(observed.outcome, "clear")

    def test_visible_tomato_is_rejected(self):
        observed = burger.inspect_recipe(["bun", "tomato"], burger.CATALOG)
        self.assertFalse(observed.accepted)
        self.assertEqual(observed.prohibited, ("tomato",))

    def test_tomato_in_sauce_is_rejected(self):
        observed = burger.inspect_recipe(["bun", "ketchup"], burger.CATALOG)
        self.assertFalse(observed.accepted)
        self.assertIn("tomato", observed.leaf_ingredients)

    def test_naive_checker_misses_the_seeded_fault(self):
        recipe = ["bun", "patty", "ketchup"]
        self.assertTrue(burger.naive_top_level_check(recipe))
        self.assertFalse(burger.inspect_recipe(recipe, burger.CATALOG).accepted)

    def test_unknown_composition_is_not_approved(self):
        observed = burger.inspect_recipe(["bun", "mystery"], burger.CATALOG)
        self.assertFalse(observed.accepted)
        self.assertEqual(observed.outcome, "inconclusive")

    def test_nested_sauce_is_expanded(self):
        catalog = {**burger.CATALOG, "special": ("ketchup", "lettuce")}
        self.assertEqual(burger.inspect_recipe(["special"], catalog).prohibited, ("tomato",))

    def test_cycle_is_inconclusive(self):
        observed = burger.inspect_recipe(["a"], {"a": ("b",), "b": ("a",)})
        self.assertFalse(observed.accepted)
        self.assertEqual(observed.outcome, "inconclusive")

    def test_shared_component_is_not_a_cycle(self):
        catalog = {**burger.CATALOG, "one": ("lettuce",), "two": ("lettuce",)}
        self.assertTrue(burger.inspect_recipe(["one", "two"], catalog).accepted)

    def test_invalid_component_definition_is_not_approved(self):
        self.assertFalse(burger.inspect_recipe(["sauce"], {"sauce": "tomato"}).accepted)

    def test_empty_recipe_is_inconclusive(self):
        self.assertEqual(burger.inspect_recipe([], burger.CATALOG).outcome, "inconclusive")

    def test_forbidden_composite_name_is_also_rejected(self):
        self.assertFalse(burger.inspect_recipe(["ketchup"], burger.CATALOG, frozenset({"ketchup"})).accepted)

    def test_deep_catalog_terminates_without_approval(self):
        catalog = {f"x{i}": (f"x{i+1}",) for i in range(100)}
        catalog["x100"] = ()
        self.assertFalse(burger.inspect_recipe(["x0"], catalog).accepted)


if __name__ == "__main__":
    unittest.main()
