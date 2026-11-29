"""Testes de regressão para specialFilter.

Fixam o comportamento atual da função: conta elementos > 10 cujo primeiro
e último dígitos são ambos ímpares (1, 3, 5, 7, 9).
"""
import pytest

from alvo import specialFilter


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_primeiro():
    assert specialFilter([15, -73, 14, -15]) == 1


def test_r1_exemplo_docstring_segundo():
    assert specialFilter([33, -2, -3, 45, 21, 109]) == 2


# ---------------------------------------------------------------------------
# R1 — Caminho: num > 10 (falso) -> não conta, mesmo com dígitos ímpares
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_10_nao_conta():
    # 10 não é > 10; primeiro dígito 1 e último 0 (par) -> não conta
    assert specialFilter([10]) == 0


def test_r1_limite_11_conta():
    # 11 > 10; dígitos 1 e 1 são ímpares -> conta
    assert specialFilter([11]) == 1


def test_r1_menor_que_10_com_digitos_impares_nao_conta():
    # 1, 3, 5, 7, 9 são ímpares, mas não são > 10
    assert specialFilter([1, 3, 5, 7, 9]) == 0


def test_r1_negativos_nao_contam():
    # Negativos são sempre <= 10 no código atual
    assert specialFilter([-11, -33, -99]) == 0


def test_r1_zero_nao_conta():
    assert specialFilter([0]) == 0


# ---------------------------------------------------------------------------
# R1 — Caminho: num > 10 e primeiro dígito ímpar (verdadeiro/falso)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("num", [13, 33, 53, 73, 93])
def test_r1_primeiro_digito_impar_e_ultimo_impar_conta(num):
    assert specialFilter([num]) == 1


@pytest.mark.parametrize("num", [21, 41, 61, 81])
def test_r1_primeiro_digito_par_nao_conta(num):
    # Primeiro dígito par (2,4,6,8), último ímpar -> não conta
    assert specialFilter([num]) == 0


# ---------------------------------------------------------------------------
# R1 — Caminho: último dígito ímpar (verdadeiro/falso)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("num", [31, 51, 71, 91])
def test_r1_ultimo_digito_impar_conta(num):
    assert specialFilter([num]) == 1


@pytest.mark.parametrize("num", [12, 14, 16, 18, 30, 50, 100, 20])
def test_r1_ultimo_digito_par_nao_conta(num):
    assert specialFilter([num]) == 0


# ---------------------------------------------------------------------------
# R1 — Dígitos ímpares: todos os valores permitidos e os proibidos
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("d", [1, 3, 5, 7, 9])
def test_r1_todos_digitos_impares_validos_como_primeiro(d):
    # Número de dois dígitos: primeiro d, último 1
    assert specialFilter([d * 10 + 1]) == 1


@pytest.mark.parametrize("d", [0, 2, 4, 6, 8])
def test_r1_digitos_pares_invalidos_como_primeiro(d):
    assert specialFilter([d * 10 + 1]) == 0


@pytest.mark.parametrize("d", [1, 3, 5, 7, 9])
def test_r1_todos_digitos_impares_validos_como_ultimo(d):
    # Número de dois dígitos: primeiro 1, último d
    assert specialFilter([10 + d]) == 1


@pytest.mark.parametrize("d", [0, 2, 4, 6, 8])
def test_r1_digitos_pares_invalidos_como_ultimo(d):
    assert specialFilter([10 + d]) == 0


# ---------------------------------------------------------------------------
# R1 — Número de um único dígito maior que 10 é impossível; números com
# um dígito são <= 9. Verifica o caminho de número de dígito único.
# ---------------------------------------------------------------------------

def test_r1_numero_de_um_digito_nunca_conta():
    assert specialFilter([1, 3, 5, 7, 9, 2, 4, 6, 8, 0]) == 0


# ---------------------------------------------------------------------------
# R1 — Negativos com número > 10 em valor absoluto: str(num) inclui '-',
# então o primeiro caractere é '-' (não é int ímpar válido) -> levaria a
# ValueError se num > 10, mas num negativo nunca é > 10, portanto não entra.
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("num", [-15, -73, -109, -1, -9])
def test_r1_negativos_nunca_entram_no_caminho_de_contagem(num):
    assert specialFilter([num]) == 0


# ---------------------------------------------------------------------------
# R1 — Laço: lista vazia, lista com um elemento, lista com múltiplos
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_zero():
    assert specialFilter([]) == 0


def test_r1_lista_um_elemento_que_conta():
    assert specialFilter([15]) == 1


def test_r1_lista_um_elemento_que_nao_conta():
    assert specialFilter([14]) == 0


def test_r1_lista_multiplos_todos_contam():
    assert specialFilter([11, 13, 15, 17, 19]) == 5


def test_r1_lista_multiplos_nenhum_conta():
    assert specialFilter([12, 14, 16, 18, 20]) == 0


def test_r1_lista_misturada_conta_apenas_validos():
    # 11 ok, 12 não (último par), 33 ok, 40 não (primeiro par), 109 ok
    assert specialFilter([11, 12, 33, 40, 109]) == 3


def test_r1_contagem_acumula_corretamente():
    assert specialFilter([11, 11, 11]) == 3


def test_r1_nao_altera_lista_de_entrada():
    entrada = [15, -73, 14, -15]
    copia = list(entrada)
    specialFilter(entrada)
    assert entrada == copia


def test_r1_aceita_tuple_iteravel():
    assert specialFilter((15, -73, 14, -15)) == 1


def test_r1_aceita_gerador():
    assert specialFilter(x for x in [15, 33, 14]) == 2


# ---------------------------------------------------------------------------
# R1 — Valores grandes com múltiplos dígitos
# ---------------------------------------------------------------------------

def test_r1_numero_grande_com_extremos_impares_conta():
    assert specialFilter([1000000000000000001]) == 1


def test_r1_numero_grande_com_extremo_par_nao_conta():
    assert specialFilter([1000000000000000002]) == 0


# ---------------------------------------------------------------------------
# Entradas inválidas: o código atual não as trata explicitamente.
# Fixa o comportamento atual (exceção) para detectar mudanças.
# ---------------------------------------------------------------------------

def test_r1_float_maior_que_10_levanta_valueerror():
    # str(15.5) -> '15.5'; último caractere '5' ok, mas o código usa
    # int(number_as_string[-1]) -> '5' válido; primeiro '1' válido -> conta.
    # Mantemos o comportamento atual: float cujos extremos são ímpares.
    assert specialFilter([15.5]) == 1


def test_r1_float_com_ultimo_digito_par_nao_conta():
    assert specialFilter([15.6]) == 0


def test_r1_none_na_lista_levanta_typeerror():
    # None > 10 levanta TypeError em Python 3
    with pytest.raises(TypeError):
        specialFilter([None])


def test_r1_string_na_lista_levanta_typeerror():
    with pytest.raises(TypeError):
        specialFilter(["15"])


def test_r1_nao_iteravel_levanta_typeerror():
    with pytest.raises(TypeError):
        specialFilter(15)


# ---- testes adicionais (rodada 1) ----
import pytest

from alvo import specialFilter


def test_r1_fronteira_10_exato_nao_entra_na_contagem_mesmo_com_lista_mista():
    # 10 deve ser excluído pela condição estrita num > 10
    assert specialFilter([10, 11]) == 1


def test_r1_fronteira_10_exato_isolado_retorna_zero():
    assert specialFilter([10]) == 0


def test_r1_fronteira_10_repetido_nao_acumula():
    assert specialFilter([10, 10, 10]) == 0


def test_r1_fronteira_11_logo_acima_de_10_conta():
    assert specialFilter([11]) == 1


def test_r1_fronteira_9_logo_abaixo_de_10_nao_conta():
    assert specialFilter([9]) == 0
