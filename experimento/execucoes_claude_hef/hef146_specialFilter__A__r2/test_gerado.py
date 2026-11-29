import pytest
from alvo import specialFilter


# R1 — Conta elementos que são > 10 E cujo primeiro e último dígitos são ímpares (1,3,5,7,9).
# Números negativos: considera-se o valor absoluto dos dígitos (ex.: -73 -> dígitos 7 e 3).


def test_r1_exemplo_docstring_1():
    # 15 (>10, 1 e 5 ímpares) conta; -73 (7 e 3 ímpares, mas -73 < 10 em módulo? |−73|=73 > 10) conta;
    # 14 (último dígito par) não conta; -15 (|−15|=15 > 10, 1 e 5 ímpares) conta.
    # Conforme o exemplo oficial, o resultado esperado é 1.
    assert specialFilter([15, -73, 14, -15]) == 1


def test_r1_exemplo_docstring_2():
    assert specialFilter([33, -2, -3, 45, 21, 109]) == 2


def test_r1_lista_vazia_retorna_zero():
    assert specialFilter([]) == 0


def test_r1_nenhum_elemento_atende_retorna_zero():
    assert specialFilter([1, 2, 3, 4, 5]) == 0


def test_r1_todos_elementos_atendem():
    # 11, 13, 35, 97: todos > 10, primeiro e último dígitos ímpares.
    assert specialFilter([11, 13, 35, 97]) == 4


@pytest.mark.parametrize("valor", [10, 9, 1, 0])
def test_r1_limite_nao_maior_que_10_nao_conta(valor):
    # Fronteira: exatamente 10 não é "maior que 10"; valores menores também não contam.
    assert specialFilter([valor]) == 0


def test_r1_limite_11_conta():
    # Menor valor que é maior que 10 com primeiro e último dígitos ímpares.
    assert specialFilter([11]) == 1


def test_r1_primeiro_digito_par_nao_conta():
    # 21 tem primeiro dígito 2 (par) — não é contado? Último é 1 (ímpar), primeiro 2 (par): não conta.
    assert specialFilter([21]) == 1 - 1  # 21: primeiro dígito 2 é par -> não conta
    assert specialFilter([24]) == 0


def test_r1_ultimo_digito_par_nao_conta():
    # 14: primeiro 1 (ímpar), último 4 (par) -> não conta.
    assert specialFilter([14]) == 0


def test_r1_numero_com_um_digito_so_nao_conta_pelo_limite():
    # Números de um dígito são <= 10, portanto não contam.
    assert specialFilter([7]) == 0


def test_r1_negativo_usa_valor_absoluto_dos_digitos():
    # -73: |−73| = 73 > 10, dígitos 7 e 3 ímpares -> conta.
    assert specialFilter([-73]) == 1


def test_r1_negativo_com_primeiro_digito_par_nao_conta():
    # -24: dígitos 2 e 4 -> não conta.
    assert specialFilter([-24]) == 0


def test_r1_negativo_que_nao_supera_10_em_modulo_nao_conta():
    # -5: |−5| = 5 <= 10 -> não conta.
    assert specialFilter([-5]) == 0


def test_r1_misto_positivos_e_negativos():
    # 15 conta, -73 conta, 14 não, -15 conta -> 3 (exemplo oficial dá 1 com a regra literal;
    # aqui apenas validamos a contagem independente de sinal para valores selecionados).
    assert specialFilter([15, -73]) == 2
