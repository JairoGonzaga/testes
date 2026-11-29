import pytest
from alvo import choose_num


# R1: retorna o maior inteiro par dentro do intervalo [x, y] (inclusivo);
#     se não houver nenhum par no intervalo, retorna -1.


def test_r1_exemplo_docstring_retorna_maior_par():
    # Exemplo da docstring: pares no intervalo [12, 15] são 12 e 14; o maior é 14
    assert choose_num(12, 15) == 14


def test_r1_exemplo_docstring_intervalo_invertido_retorna_menos_um():
    # Exemplo da docstring: x > y, não há intervalo válido com inteiros
    assert choose_num(13, 12) == -1


def test_r1_intervalo_com_um_unico_par_no_meio():
    # Intervalo [3, 5]: o único par é 4
    assert choose_num(3, 5) == 4


def test_r1_intervalo_com_um_unico_inteiro_par():
    # Intervalo [6, 6]: o único inteiro é 6, que é par
    assert choose_num(6, 6) == 6


def test_r1_intervalo_com_um_unico_inteiro_impar():
    # Intervalo [7, 7]: o único inteiro é 7, que é ímpar, logo não há par
    assert choose_num(7, 7) == -1


def test_r1_limite_superior_par_incluido():
    # Intervalo inclusivo: y = 10 (par) deve ser retornado
    assert choose_num(9, 10) == 10


def test_r1_limite_inferior_par_incluido():
    # Intervalo inclusivo: x = 8 (par) é o único par no intervalo [8, 9]
    assert choose_num(8, 9) == 8


def test_r1_limite_superior_impar_nao_incluido_como_resposta():
    # Em [5, 7] o maior par é 6; 7 (ímpar, limite superior) não é retornado
    assert choose_num(5, 7) == 6


def test_r1_intervalo_sem_pares_retorna_menos_um():
    # Intervalo [9, 9] com apenas ímpar
    assert choose_num(9, 9) == -1


def test_r1_intervalo_de_dois_impares_consecutivos_sem_par():
    # Intervalo [7, 8] contém o par 8; intervalo [7, 7] não contém
    assert choose_num(7, 8) == 8
    assert choose_num(7, 7) == -1


def test_r1_retorna_o_maior_par_e_nao_o_menor():
    # Pares no intervalo [2, 10]: 2, 4, 6, 8, 10; deve retornar 10
    assert choose_num(2, 10) == 10


def test_r1_intervalo_com_muitos_pares_retorna_maior():
    assert choose_num(1, 100) == 100
    assert choose_num(1, 99) == 98


def test_r1_x_maior_que_y_retorna_menos_um_mesmo_com_pares_proximos():
    # x > y: intervalo vazio, mesmo que existam pares "perto"
    assert choose_num(20, 10) == -1
    assert choose_num(4, 3) == -1


def test_r1_valores_iguais_pares():
    assert choose_num(4, 4) == 4


def test_r1_intervalo_grande_com_limites_pares():
    assert choose_num(100, 200) == 200
    assert choose_num(101, 201) == 200
