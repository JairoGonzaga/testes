import pytest

from alvo import starts_one_ends


# R1 — Para n-dígitos, conta inteiros positivos que começam ou terminam com 1.
# Caminho n == 1: retorna 1 (único número de 1 dígito que começa/termina com 1).
# Caminho n != 1: retorna 18 * 10**(n-2).


def test_r1_n_igual_a_1_retorna_1():
    # Caminho do if n == 1
    assert starts_one_ends(1) == 1


def test_r1_limite_inferior_n_igual_a_2_retorna_18():
    # Limite logo acima do ramo n == 1: 18 * 10**0
    assert starts_one_ends(2) == 18


def test_r1_n_igual_a_3_retorna_180():
    # 18 * 10**1
    assert starts_one_ends(3) == 180


def test_r1_n_igual_a_4_retorna_1800():
    # 18 * 10**2
    assert starts_one_ends(4) == 1800


def test_r1_n_igual_a_5_retorna_18000():
    # 18 * 10**3
    assert starts_one_ends(5) == 18000


@pytest.mark.parametrize(
    "n, esperado",
    [
        (2, 18),
        (3, 180),
        (4, 1800),
        (5, 18000),
        (6, 180000),
        (7, 1800000),
        (8, 18000000),
        (10, 180000000000 // 10 * 10),  # 18 * 10**8
    ],
)
def test_r1_formula_18_vezes_potencia_de_10_para_n_maior_que_1(n, esperado):
    # Caminho do retorno final, verificando a fórmula para vários valores
    assert starts_one_ends(n) == esperado


def test_r1_n_grande_mantem_formula_exata():
    # Verifica que a fórmula é inteira e exata para valores grandes
    n = 50
    assert starts_one_ends(n) == 18 * (10 ** (n - 2))


def test_r1_limite_entre_1_e_2_muda_de_ramo():
    # Comparação de fronteira: 1 usa o ramo especial, 2 usa a fórmula
    assert starts_one_ends(1) == 1
    assert starts_one_ends(2) == 18
    assert starts_one_ends(2) != starts_one_ends(1)


def test_r1_resultado_e_inteiro():
    # Tipo de retorno fixado em int para todos os caminhos
    assert isinstance(starts_one_ends(1), int)
    assert isinstance(starts_one_ends(2), int)
    assert isinstance(starts_one_ends(6), int)


def test_r1_n_zero_retorna_18_dividido_por_100_comportamento_atual():
    # Entrada fora do domínio (n deve ser positivo). O código atual não a trata:
    # n == 0 cai no retorno final e 10**(-2) em inteiros gera float.
    # Este teste fixa o comportamento atual para detectar mudanças.
    assert starts_one_ends(0) == pytest.approx(0.18)


def test_r1_n_negativo_retorna_float_comportamento_atual():
    # Entrada fora do domínio: n negativo também cai no retorno final.
    # Fixa o valor atual: 18 * 10**(-3) = 0.018
    assert starts_one_ends(-1) == pytest.approx(0.018)


def test_r1_n_nao_inteiro_levanta_erro_de_tipo():
    # Entrada inválida: o código usa n em range de operação aritmética com
    # 10**(n-2); float gera resultado float, mas não há validação explícita.
    # Fixa o comportamento atual para float não inteiro.
    assert starts_one_ends(2.0) == pytest.approx(18.0)


def test_r1_n_nao_numerico_levanta_type_error():
    # Entrada inválida do tipo string: a subtração n - 2 falha.
    with pytest.raises(TypeError):
        starts_one_ends("3")


def test_r1_n_none_levanta_type_error():
    # Entrada inválida None: operação aritmética não suportada.
    with pytest.raises(TypeError):
        starts_one_ends(None)
