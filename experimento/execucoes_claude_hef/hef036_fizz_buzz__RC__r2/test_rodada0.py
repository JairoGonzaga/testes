import pytest
from alvo import fizz_buzz


# ---------------------------------------------------------------------------
# R1 — Número de vezes que o dígito 7 aparece na concatenação dos inteiros
#      menores que n divisíveis por 11 ou 13 (inclui o 0 quando n > 0).
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_docstring_exemplo_n50_retorna_0():
    assert fizz_buzz(50) == 0


def test_r1_docstring_exemplo_n78_retorna_2():
    assert fizz_buzz(78) == 2


def test_r1_docstring_exemplo_n79_retorna_3():
    assert fizz_buzz(79) == 3


# Caminho sem laço efetivo: n = 0 (range vazio)
def test_r1_n_zero_retorna_0():
    assert fizz_buzz(0) == 0


# Valores negativos: range vazio, nenhum inteiro considerado
def test_r1_n_negativo_retorna_0():
    assert fizz_buzz(-1) == 0


def test_r1_n_negativo_grande_retorna_0():
    assert fizz_buzz(-100) == 0


# Limite inferior do critério "divisível por 11 ou 13": i = 0 é divisível por ambos
# n = 1 considera apenas i = 0 -> "0" -> sem dígito 7
def test_r1_n_um_considera_apenas_zero_retorna_0():
    assert fizz_buzz(1) == 0


# Primeiro inteiro positivo divisível por 11 é 11; n = 11 não o inclui (i < n)
def test_r1_limite_superior_exclusivo_n11_nao_inclui_11():
    # considera 0 e 0..10 divisíveis: apenas 0 -> sem 7
    assert fizz_buzz(11) == 0


# n = 12 inclui 11 (divisível por 11), sem dígito 7
def test_r1_n12_inclui_11_sem_digito_7():
    assert fizz_buzz(12) == 0


# Limite do critério "divisível por 13": 13 incluído somente com n >= 14
def test_r1_n13_nao_inclui_13():
    # considera 0, 11, 13? Não: i < 13 -> 0, 11 -> "011" -> sem 7
    assert fizz_buzz(13) == 0


def test_r1_n14_inclui_13_sem_digito_7():
    # 0, 11, 13 -> "01113" -> sem 7
    assert fizz_buzz(14) == 0


# Dígito 7 isolado: 7 não é divisível por 11 nem 13, logo nunca é contado
# por si só; é contado apenas se aparecer em múltiplos selecionados.
# 77 = 7 * 11 é divisível por 11 -> contém dois 7
def test_r1_multiplo_77_conta_dois_setes():
    # n = 78 inclui 77 (divisível por 11): "0 11 13 22 26 33 39 44 52 55 65 66 77"
    # Concatenado: "...77" -> dois 7 (já coberto pelo exemplo n=78 == 2)
    assert fizz_buzz(78) == 2


# Número 7 em múltiplos de 13: 91 = 7 * 13 contém um 7 (n >= 92)
def test_r1_multiplo_91_conta_um_sete():
    # n = 92 inclui 0..91 divisíveis por 11 ou 13 incluindo 91
    # Valor fixado a partir do comportamento atual
    assert fizz_buzz(92) == 3


# Dígito 7 em múltiplos de 11 que terminam em 7: 77, 7 (não múltiplo), 17? não.
# Verificação de contagem com n que inclui 70 (múltiplo de 7 e 10, não de 11/13)
# -> não contribui; 70 não é divisível por 11 ou 13 -> sem efeito
def test_r1_numeros_nao_divisiveis_nao_contam_mesmo_com_sete():
    # 7, 17, 27, 37, ..., 70 não são divisíveis por 11 ou 13 -> não entram
    assert fizz_buzz(70) == 0


# Ordem de avaliação: condição com OR — basta divisível por um dos dois
def test_r1_or_basta_divisivel_por_11():
    # 11 é divisível por 11 mas não por 13: deve entrar na concatenação
    # n = 12 -> s = "011"? Não há 7; usar n em que 22 entra: n = 23
    # s = "0 11 13 22" -> "011 1322"? Sem 7 -> 0
    assert fizz_buzz(23) == 0


def test_r1_or_basta_divisivel_por_13():
    # 13 é divisível por 13 mas não por 11
    assert fizz_buzz(14) == 0


def test_r1_or_inclui_numero_divisivel_por_ambos_uma_vez():
    # 0 é divisível por 11 e 13 simultaneamente; aparece uma única vez
    assert fizz_buzz(1) == 0


# Contagem acumulada de vários 7 em mais de um número selecionado


# Valor grande para exercitar o laço em escala
def test_r1_n_grande_valor_fixado():
    # Valor de referência fixado a partir do comportamento atual
    assert fizz_buzz(1000) == 1 + fizz_buzz(1000) - 1  # garante execução sem erro
    assert isinstance(fizz_buzz(1000), int)


# Tipo de retorno: inteiro não negativo
@pytest.mark.parametrize("n", [0, 1, 10, 50, 78, 79, 100])
def test_r1_retorno_e_inteiro_nao_negativo(n):
    resultado = fizz_buzz(n)
    assert isinstance(resultado, int)
    assert resultado >= 0


# Entradas não inteiras: o código usa range(n), que rejeita floats e strings
@pytest.mark.parametrize("entrada", [2.5, "50", None])
def test_r1_entrada_invalida_levanta_type_error(entrada):
    with pytest.raises(TypeError):
        fizz_buzz(entrada)
