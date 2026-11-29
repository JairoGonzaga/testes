import pytest
from alvo import add


# R1 — soma dos elementos pares que estão em índices ímpares

def test_r1_exemplo_da_docstring():
    # Exemplo documentado: índice 1 tem 2 (par) -> 2; índice 3 tem 7 (ímpar) -> ignorado
    assert add([4, 2, 6, 7]) == 2


def test_r1_lista_com_um_elemento_retorna_zero():
    # range(1, 1, 2) é vazio: nenhum índice ímpar existe
    assert add([5]) == 0


def test_r1_lista_com_um_elemento_par_retorna_zero():
    assert add([4]) == 0


def test_r1_lista_com_dois_elementos_par_em_indice_impar():
    # índice 1 = 2 (par)
    assert add([1, 2]) == 2


def test_r1_lista_com_dois_elementos_impar_em_indice_impar():
    # índice 1 = 3 (ímpar) -> ignorado
    assert add([1, 3]) == 0


def test_r1_indice_impar_impar_ignorado():
    # índices ímpares: 1 (3, ímpar), 3 (5, ímpar) -> 0
    assert add([2, 3, 4, 5]) == 0


def test_r1_somente_indices_pares_nao_contam():
    # índices pares 0, 2, 4 contêm pares, mas não são considerados
    assert add([2, 1, 4, 1, 6]) == 0


def test_r1_todos_indices_impares_pares():
    # índices 1, 3, 5 = 2, 4, 6 -> soma 12
    assert add([0, 2, 0, 4, 0, 6]) == 12


def test_r1_todos_indices_impares_impares():
    assert add([0, 1, 0, 3, 0, 5]) == 0


def test_r1_mistura_pares_e_impares_em_indices_impares():
    # índices ímpares: 1 (2 par), 3 (5 ímpar), 5 (8 par) -> 2 + 8 = 10
    assert add([9, 2, 9, 5, 9, 8]) == 10


def test_r1_zero_em_indice_impar_conta_como_par():
    # 0 % 2 == 0 -> contribui com 0 para a soma
    assert add([1, 0, 1, 0]) == 0


def test_r1_zero_em_indice_impar_com_outro_par():
    # índice 1 = 0 (par, soma 0), índice 3 = 4 (par, soma 4)
    assert add([1, 0, 1, 4]) == 4


def test_r1_negativo_par_em_indice_impar_conta():
    # -2 % 2 == 0 em Python -> conta
    assert add([0, -2]) == -2


def test_r1_negativo_impar_em_indice_impar_ignorado():
    # -3 % 2 == 1 -> ignorado
    assert add([0, -3]) == 0


def test_r1_mistura_positivos_e_negativos_pares():
    # índices ímpares: 1 (-4 par), 3 (6 par), 5 (-7 ímpar) -> -4 + 6 = 2
    assert add([1, -4, 1, 6, 1, -7]) == 2


def test_r1_lista_com_tamanho_par_ultimo_indice_impar_incluido():
    # tamanho 4: último índice ímpar é 3
    assert add([0, 2, 0, 4]) == 6


def test_r1_lista_com_tamanho_impar_ultimo_indice_impar_excluido():
    # tamanho 5: índices ímpares são 1 e 3 (índice 4 não é ímpar)
    assert add([0, 2, 0, 4, 6]) == 6


def test_r1_valor_grande_em_indice_impar():
    assert add([0, 1000000]) == 1000000


def test_r1_soma_de_varios_pares_em_indices_impares():
    # índices ímpares: 1, 3, 5, 7 com valores 2, 4, 6, 8 -> 20
    assert add([0, 2, 0, 4, 0, 6, 0, 8]) == 20


def test_r1_resultado_independe_de_elementos_em_indices_pares():
    # Mesmos índices ímpares, índices pares diferentes -> mesmo resultado
    assert add([100, 2, 200, 4]) == add([-5, 2, 7, 4]) == 6


def test_r1_lista_vazia_levanta_erro_nao_documentado():
    # A especificação diz "non-empty"; o código atual lança IndexError? Não:
    # range(1, 0, 2) é vazio, então retorna 0 sem erro.
    assert add([]) == 0


def test_r1_entrada_nao_lista_string_comportamento_atual():
    # Strings são indexáveis; caracteres não são inteiros. Verifica o comportamento atual.
    with pytest.raises(TypeError):
        add(["a", "b"])


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        add(None)


def test_r1_float_em_indice_impar_mantem_comportamento_atual():
    # 2.0 % 2 == 0.0 -> conta como par; soma retorna float
    assert add([0, 2.0]) == 2.0


def test_r1_float_impar_em_indice_impar_ignorado():
    assert add([0, 3.0]) == 0
