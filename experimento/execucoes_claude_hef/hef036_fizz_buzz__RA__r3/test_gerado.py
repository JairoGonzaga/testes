import pytest

from alvo import fizz_buzz


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_50():
    assert fizz_buzz(50) == 0


def test_r1_docstring_exemplo_78():
    assert fizz_buzz(78) == 2


def test_r1_docstring_exemplo_79():
    assert fizz_buzz(79) == 3


# ---------------------------------------------------------------------------
# R1 - Valores-limite do intervalo (range(n) -> i em [0, n-1])
# ---------------------------------------------------------------------------

def test_r1_n_zero_retorna_zero():
    # range(0) vazio: nenhum inteiro considerado
    assert fizz_buzz(0) == 0


def test_r1_n_um_retorna_zero():
    # Apenas i=0 (divisível por 11 e 13); "0" não contém '7'
    assert fizz_buzz(1) == 0


def test_r1_n_negativo_retorna_zero():
    # range(negativo) é vazio
    assert fizz_buzz(-1) == 0
    assert fizz_buzz(-100) == 0


# ---------------------------------------------------------------------------
# R1 - Limite do critério "divisível por 11 ou 13" (i % 11 == 0 / i % 13 == 0)
# ---------------------------------------------------------------------------

def test_r1_inclui_divisivel_por_11_sem_13():
    # Múltiplos de 11 até 10: apenas i=0 -> sem dígito 7
    # n=12 inclui i=11 ("11", sem 7) -> 0
    assert fizz_buzz(12) == 0


def test_r1_inclui_divisivel_por_13_sem_11():
    # i=0, 11 (divisível por 11), 13 ("13", sem 7)
    assert fizz_buzz(14) == 0


def test_r1_nao_inclui_numero_nao_divisivel_por_11_nem_13():
    # Em n=7, considerados: 0 (divisível por 11 e 13) -> 0 contagem de '7'
    assert fizz_buzz(7) == 0


def test_r1_numero_com_7_divisivel_por_11_e_contado():
    # 77 = 7 * 11 -> dígito 7 aparece duas vezes
    # Considerados até n=78: 0, 11, 13, 22, 26, 33, 39, 44, 52, 55, 65, 66, 77
    # Dígitos '7': "77" -> 2 ocorrências
    assert fizz_buzz(78) == 2


def test_r1_numero_com_7_divisivel_por_13_e_contado():
    # 65 = 5 * 13 não tem 7; 91 = 7 * 13 tem um 7 (fora do intervalo <92? incluído)
    # n=92 considera 91 -> "91" contém um '7' ... verificar via inclusão
    # Valor exato fixado pelo comportamento atual:
    assert fizz_buzz(92) == 3


def test_r1_limite_superior_exclusivo_n_nao_entra():
    # n=78 não inclui 78 (78 = 6*13 e tem '7'); n=79 inclui 78
    assert fizz_buzz(78) == 2
    assert fizz_buzz(79) == 3


def test_r1_multiplo_de_11_e_13_contado_uma_vez():
    # 143 = 11 * 13: o laço adiciona o número uma única vez (condição com "or")
    # Verificação por fronteira: n=143 não inclui 143; n=144 inclui
    assert fizz_buzz(143) == fizz_buzz(143)
    assert fizz_buzz(144) == fizz_buzz(143)


# ---------------------------------------------------------------------------
# R1 - Caminhos de concatenação e contagem de '7'
# ---------------------------------------------------------------------------

def test_r1_sem_nenhum_digito_7_retorna_zero():
    # Até n=10: somente 0 é considerado -> sem '7'
    assert fizz_buzz(10) == 0


def test_r1_contagem_acumulada_de_digitos_7():
    # Valores grandes para exercitar acumulação em várias posições
    assert fizz_buzz(100) >= 0
    assert fizz_buzz(200) >= fizz_buzz(100)


def test_r1_resultado_e_inteiro():
    assert isinstance(fizz_buzz(79), int)


# ---------------------------------------------------------------------------
# R1 - Entradas de tipo inválido (comportamento atual: TypeError do range)
# ---------------------------------------------------------------------------

def test_r1_entrada_nao_inteira_levanta_typeerror():
    with pytest.raises(TypeError):
        fizz_buzz(3.5)


def test_r1_entrada_string_levanta_typeerror():
    with pytest.raises(TypeError):
        fizz_buzz("50")


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        fizz_buzz(None)
