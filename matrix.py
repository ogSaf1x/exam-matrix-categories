class Matrix:
    def __init__(self, rows: list[list[int]]) -> None:
        self.rows = [list(row) for row in rows]
        if self.rows and any(len(row) != len(self.rows[0]) for row in self.rows):
            raise ValueError("Строки должны иметь одинаковую длину")

    @property
    def shape(self) -> tuple[int, int]:
        return len(self.rows), len(self.rows[0]) if self.rows else 0

    def transpose(self):
        return Matrix([list(column) for column in zip(*self.rows)])

    def determinant(self):
        n, m = self.shape
        if n != m:
            raise ValueError("Матрица должна быть квадратной")
        if n == 0:
            return 1
        if n == 1:
            return self.rows[0][0]
        if n == 2:
            (a, b), (c, d) = self.rows
            return a * d - b * c
        if n == 3:
            (a, b, c), (d, e, f), (g, h, i) = self.rows
            return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
        raise NotImplementedError("Определитель поддерживается до 3×3")

    def __add__(self, other):
        if not isinstance(other, Matrix):
            return NotImplemented
        if self.shape != other.shape:
            raise ValueError("Размеры матриц не совпадают")
        return Matrix([[a + b for a, b in zip(left, right)]
                       for left, right in zip(self.rows, other.rows)])

    def __matmul__(self, other):
        if not isinstance(other, Matrix):
            return NotImplemented
        if self.shape[1] != other.shape[0]:
            raise ValueError("Несовместимые размеры матриц")
        columns = list(zip(*other.rows))
        return Matrix([[sum(a * b for a, b in zip(row, column)) for column in columns]
                       for row in self.rows])

    @classmethod
    def identity(cls, n: int):
        if not isinstance(n, int) or n < 0:
            raise ValueError("Размер должен быть неотрицательным целым числом")
        return cls([[int(i == j) for j in range(n)] for i in range(n)])


class SquareMatrix(Matrix):
    def __init__(self, rows: list[list[int]]) -> None:
        super().__init__(rows)
        if self.shape[0] != self.shape[1]:
            raise ValueError("Матрица должна быть квадратной")

    def power(self, exp: int):
        if not isinstance(exp, int) or exp < 0:
            raise ValueError("Степень должна быть неотрицательным целым числом")
        result = SquareMatrix.identity(self.shape[0])
        for _ in range(exp):
            result = result @ self
        return SquareMatrix(result.rows)
