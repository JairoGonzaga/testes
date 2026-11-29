```python
import pytest
from alvo import change_base


# R1 — Conversão de base numérica, retornando string.

def test_r1_exemplo_docstring_base_3():
    # Exemplo da docstring: 8 em base 3 é '22'
    assert change_base(8, 3) == '22'


def test_r1_exemplo_docstring_base_2_potencia_de_dois():
    # Exemplo da docstring: 8 em base 2 é '1000'
    assert change_base(8, 2) == '1000'


def test_r1_exemplo_docstring_base_2_sem_potencia():
    # Exemplo da docstring: 7 em base 2 é '111'
    assert change_base(7, 2) == '111'


def test_r1_retorna_string():
    # O retorno deve ser uma representação em string
    assert isinstance(change_base(8, 3), str)


def test_r1_zero_em_qualquer_base():
    # Zero representado em qualquer base é '0'
    assert change_base(0, 2) == '0'
    assert change_base(0, 3) == '0'


def test_r1_um_em_base_2():
    # Valor 1 em base 2 é '1'
    assert change_base(1, 2) == '1'


def test_r1_base_menor_que_10_limite_superior():
    # Base 9 (maior base válida pela regra "bases menores que 10")
    # 8 em base 9 é '8'
    assert change_base(8, 9) == '8'


def test_r1_base_9_com_valor_maior_que_base():
    # 9 em base 9 é '10'
    assert change_base(9, 9) == '10'


def test_r1_base_2_limite_inferior_valido():
    # Base 2 é a menor base válida (fronteira inferior)
    assert change_base(5, 2) == '101'
</reasoning_effort>
