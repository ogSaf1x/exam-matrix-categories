import unittest
from unittest.mock import patch

from matrix import Matrix, SquareMatrix


class MatrixTests(unittest.TestCase):
    def test_shape_and_validation(self):
        self.assertEqual(Matrix([[1, 2, 3], [4, 5, 6]]).shape, (2, 3))
        with self.assertRaises(ValueError):
            Matrix([[1, 2], [3]])
        with self.assertRaises(ValueError):
            SquareMatrix([[1, 2, 3], [4, 5, 6]])

    def test_transpose_and_add(self):
        matrix = Matrix([[1, 2], [3, 4]])
        self.assertEqual(matrix.transpose().rows, [[1, 3], [2, 4]])
        self.assertEqual(matrix.rows, [[1, 2], [3, 4]])
        self.assertEqual((matrix + Matrix([[5, 6], [7, 8]])).rows, [[6, 8], [10, 12]])
        with self.assertRaises(ValueError):
            matrix + Matrix([[1, 2, 3]])

    def test_multiplication(self):
        a = Matrix([[1, 2], [3, 4]])
        self.assertEqual((a @ Matrix([[5, 6], [7, 8]])).rows, [[19, 22], [43, 50]])
        with self.assertRaises(ValueError):
            a @ Matrix([[1, 2, 3]])

    def test_determinants(self):
        self.assertEqual(Matrix([[5]]).determinant(), 5)
        self.assertEqual(Matrix([[1, 2], [3, 4]]).determinant(), -2)
        self.assertEqual(Matrix([[1, 2, 3], [4, 5, 6], [7, 8, 10]]).determinant(), -3)
        with self.assertRaises(NotImplementedError):
            Matrix.identity(4).determinant()

    def test_power(self):
        matrix = SquareMatrix([[1, 1], [1, 0]])
        self.assertEqual(matrix.power(0).rows, [[1, 0], [0, 1]])
        self.assertEqual(matrix.power(3).rows, [[3, 2], [2, 1]])
        self.assertFalse(hasattr(Matrix([[1]]), "power"))
        with self.assertRaises(ValueError):
            matrix.power(-1)

    def test_power_uses_matmul(self):
        original = Matrix.__matmul__
        calls = []

        def tracked(left, right):
            calls.append(True)
            return original(left, right)

        with patch.object(Matrix, "__matmul__", tracked):
            SquareMatrix([[2]]).power(2)
        self.assertTrue(calls)


if __name__ == "__main__":
    unittest.main()
