from typing import List, Union
from pydantic import BaseModel, model_validator

Numero = Union[int, float]


class MatricesEntrada(BaseModel):
    matriz_a: List[List[Numero]]
    matriz_b: List[List[Numero]]

    @model_validator(mode="after")
    def validar_dimensiones(self):
        a = self.matriz_a
        b = self.matriz_b

        if not a or not a[0] or not b or not b[0]:
            raise ValueError("Las matrices no pueden estar vacías.")

        cols_a = len(a[0])
        if any(len(fila) != cols_a for fila in a):
            raise ValueError(
                "Todas las filas de matriz_a deben tener la misma longitud."
            )

        cols_b = len(b[0])
        if any(len(fila) != cols_b for fila in b):
            raise ValueError(
                "Todas las filas de matriz_b deben tener la misma longitud."
            )

        if cols_a != len(b):
            raise ValueError(
                f"Matrices incompatibles: matriz_a tiene {cols_a} columnas y matriz_b tiene {len(b)} filas."
            )

        return self


def multiplicar(a: List[List[Numero]], b: List[List[Numero]]) -> List[List[Numero]]:
    filas_a = len(a)
    cols_a = len(a[0])
    cols_b = len(b[0])

    return [
        [sum(a[i][k] * b[k][j] for k in range(cols_a)) for j in range(cols_b)]
        for i in range(filas_a)
    ]