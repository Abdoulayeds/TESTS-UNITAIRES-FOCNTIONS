import unittest
from fonctions import (
    addition, salutation, carre, est_pair, soustraction, division,
    est_premier, factoriel, trier, permutations, moyenne, puissance
)

class TestFonctions(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(addition(2, 3), 5)
        self.assertEqual(addition(-1, 1), 0)
        self.assertEqual(addition(0, 0), 0)

    def test_salutation(self):
        self.assertEqual(salutation("Alice"), "Bonjour, Alice!")
        self.assertEqual(salutation(""), "Bonjour, !")

    def test_carre(self):
        self.assertEqual(carre(4), 16)
        self.assertEqual(carre(0), 0)
        self.assertEqual(carre(-3), 9)

    def test_est_pair(self):
        self.assertTrue(est_pair(2))
        self.assertFalse(est_pair(3))
        self.assertTrue(est_pair(0))
        self.assertFalse(est_pair(-1))

    def test_soustraction(self):
        self.assertEqual(soustraction(5, 3), 2)
        self.assertEqual(soustraction(3, 5), -2)
        self.assertEqual(soustraction(0, 0), 0)

    def test_division(self):
        self.assertEqual(division(10, 2), 5.0)
        self.assertEqual(division(9, 3), 3.0)
        with self.assertRaises(ValueError):
            division(10, 0)

    def test_est_premier(self):
        self.assertTrue(est_premier(2))
        self.assertTrue(est_premier(3))
        self.assertFalse(est_premier(1))
        self.assertFalse(est_premier(4))
        self.assertTrue(est_premier(17))
        self.assertFalse(est_premier(18))

    def test_factoriel(self):
        self.assertEqual(factoriel(0), 1)
        self.assertEqual(factoriel(1), 1)
        self.assertEqual(factoriel(5), 120)
        self.assertEqual(factoriel(3), 6)
        with self.assertRaises(ValueError):
            factoriel(-1)

    def test_trier(self):
        self.assertEqual(trier([3, 1, 4, 1, 5]), [1, 1, 3, 4, 5])
        self.assertEqual(trier([]), [])
        self.assertEqual(trier([1]), [1])
        self.assertEqual(trier([5, 2, 8, 1]), [1, 2, 5, 8])

    def test_permutations(self):
        self.assertEqual(permutations([1, 2]), [(1, 2), (2, 1)])
        self.assertEqual(permutations([1]), [(1,)])
        self.assertEqual(len(permutations([1, 2, 3])), 6)

    def test_moyenne(self):
        self.assertEqual(moyenne([1, 2, 3, 4, 5]), 3.0)
        self.assertEqual(moyenne([10]), 10.0)
        self.assertEqual(moyenne([1, 3, 5, 7, 9]), 5.0)
        with self.assertRaises(ValueError):
            moyenne([])

    def test_puissance(self):
        self.assertEqual(puissance(2, 3), 8)
        self.assertEqual(puissance(5, 0), 1)
        self.assertEqual(puissance(3, 2), 9)
        self.assertEqual(puissance(2, -1), 0.5)

if __name__ == '__main__':
    unittest.main()