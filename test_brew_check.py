import unittest

from brew_check import Amount, check_batch, check_ingredient

RECIPE = {"Pale malt": Amount("400", "lb"), "Hops": Amount("8", "oz")}


class BrewCheck(unittest.TestCase):
    def test_enough_of_everything(self):
        stock = {"Pale malt": Amount("400", "lb"), "Hops": Amount("0.5", "lb")}   # exactly enough, in another unit
        self.assertEqual(check_batch(RECIPE, stock)[0], "yes")

    def test_one_certain_shortage_is_a_no_even_with_unknowns(self):
        stock = {"Pale malt": Amount("399.9", "lb"), "Hops": Amount(None, "oz")}
        self.assertEqual(check_batch(RECIPE, stock), ("no", {"Pale malt": "short", "Hops": "unknown"}))

    def test_unknown_is_never_enough(self):
        cases = {"no such item": None, "no amount": Amount(None, "oz"), "no unit": Amount("50", None), "a unit we can't compare": Amount("50", "bag")}
        for name, on_hand in cases.items():
            with self.subTest(name):
                self.assertEqual(check_ingredient(RECIPE["Hops"], on_hand), "unknown")
                self.assertEqual(check_batch(RECIPE, {"Pale malt": Amount("999", "lb"), "Hops": on_hand})[0], "can't confirm")

    def test_nothing_left_is_a_shortage_not_an_unknown(self):
        self.assertEqual(check_ingredient(RECIPE["Hops"], Amount("0", "oz")), "short")

    def test_an_empty_recipe_proves_nothing(self):
        self.assertEqual(check_batch({}, {})[0], "can't confirm")

    def test_small_amounts_are_exact(self):
        self.assertEqual(check_ingredient(Amount("0.3", "kg"), Amount("300", "g")), "enough")
        self.assertEqual(check_ingredient(Amount("0.3", "kg"), Amount("299.999999", "g")), "short")


if __name__ == "__main__":
    unittest.main()
