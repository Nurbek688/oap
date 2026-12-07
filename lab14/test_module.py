print("\n" + "=" * 20 + "Функцияны тексеру" + "=" * 20)
# Тестілеу үшін unittest модулі импортталады
import unittest
# Негізгі функцияны қосады
from module import scholarship
# Тестілер группасын жасайды
class ScholarshipTests(unittest.TestCase):

    # Қалыпты жағдайлар
    # test_normal функциясы қалыпты жағдайларды тексереді
    def test_normal(self):
        self.assertFalse(scholarship(70))
        self.assertFalse(scholarship(79))

    # Шекаралық жағдайлар
    # Граница бар мәндерді тексереді
    def test_boundaries(self):
        self.assertFalse(scholarship(0))
        self.assertTrue(scholarship(80))
        self.assertTrue(scholarship(100))

    # Қате мәндер
    # Ошибка баллдарды тексереді
    def test_invalid_range(self):
        with self.assertRaises(ValueError):
            scholarship(-1)

        with self.assertRaises(ValueError):
            scholarship(101)

    # Қате деректер түрі
    # Ошибка деректер түрін тексереді
    def test_invalid_type(self):
        with self.assertRaises(TypeError):
            scholarship("80")

        with self.assertRaises(TypeError):
            scholarship(None)


if __name__ == "__main__":
    unittest.main()
