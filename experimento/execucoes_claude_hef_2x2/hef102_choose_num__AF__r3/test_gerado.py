import pytest
from alvo import choose_num


# R1 - Retorna o maior inteiro par dentro do intervalo [x, y] (inclusivo);
#      se não houver nenhum, retorna -1.


def test_r1_exemplo_docstring_retorna_maior_par():
    # Exemplo fornecido na docstring: 14 é o maior par em [12, 15]
    assert choose_num(12, 15) == 14


def test_r1_exemplo_docstring_intervalo_invertido_retorna_menos_um():
    # Exemplo fornecido na docstring: x > y, não há intervalo válido
    assert choose_num(13, 12) == -1


def test_r1_x_igual_y_par_retorna_o_proprio_valor():
    # Intervalo degenerado [4, 4]: o único valor é par
    assert choose_num(4, 4) == 4


def test_r1_x_igual_y_impar_retorna_menos_um():
    # Intervalo degenerado [5, 5]: o único valor é ímpar
    assert choose_num(5, 5) == -1


def test_r1_limite_superior_par_incluido():
    # y é par e pertence ao intervalo inclusivo: deve ser retornado
    assert choose_num(10, 12) == 12


def test_r1_limite_superior_impar_usa_par_anterior():
    # y é ímpar: o maior par em [10, 13] é 12
    assert choose_num(10, 13) == 12


def test_r1_limite_inferior_par_incluido_quando_unico():
    # Intervalo [6, 7]: 6 é o único par
    assert choose_num(6, 7) == 6


def test_r1_limite_inferior_impar_sem_par_no_intervalo():
    # Intervalo [7, 7]: somente ímpar, sem par disponível
    assert choose_num(7, 7) == -1


def test_r1_intervalo_somente_impares_retorna_menos_um():
    # Intervalo [3, 5] contém 3, 4, 5 -> aqui existe 4; use [3, 3] para caso sem par
    assert choose_num(3, 3) == -1


def test_r1_intervalo_com_varios_pares_retorna_o_maior():
    # Em [1, 20] o maior par é 20
    assert choose_num(1, 20) == 20


def test_r1_intervalo_com_muitos_valores_retorna_maior_par():
    # Em [100, 107] o maior par é 106
    assert choose_num(100, 107) == 106


def test_r1_x_maior_que_y_com_valores_pares_retorna_menos_um():
    # Intervalo invertido, mesmo contendo pares nos extremos
    assert choose_num(20, 10) == -1


def test_r1_zero_como_limite_inferior():
    # Entradas positivas definidas na regra; 0 é par e está em [0, 1]
    assert choose_num(0, 1) == 0


def test_r1_intervalo_pequeno_sem_par_retorna_menos_um():
    # Intervalo [9, 9]: ímpar isolado
    assert choose_num(9, 9) == -1
