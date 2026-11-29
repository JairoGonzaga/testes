import pytest
from alvo import count_upper


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_aBCdEf_retorna_1():
    assert count_upper('aBCdEf') == 1


def test_r1_exemplo_docstring_abcdefg_retorna_0():
    assert count_upper('abcdefg') == 0


def test_r1_exemplo_docstring_dBBE_retorna_0():
    assert count_upper('dBBE') == 0


# ---------------------------------------------------------------------------
# R1 - Caminho: string vazia (laço não executa)
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_0():
    assert count_upper('') == 0


# ---------------------------------------------------------------------------
# R1 - Caminho: um único caractere (laço executa uma vez, índice 0 é par)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("entrada, esperado", [
    ('A', 1),
    ('E', 1),
    ('I', 1),
    ('O', 1),
    ('U', 1),
    ('a', 0),
    ('B', 0),
    ('z', 0),
])
def test_r1_um_caractere(entrada, esperado):
    assert count_upper(entrada) == esperado


# ---------------------------------------------------------------------------
# R1 - Limite de índice: apenas índices pares (0, 2, 4, ...) são contados
# ---------------------------------------------------------------------------

def test_r1_vogal_maiuscula_em_indice_impar_nao_conta():
    # 'B' no índice 0 não é vogal; 'A' no índice 1 é ímpar -> não conta
    assert count_upper('BA') == 0


def test_r1_vogal_maiuscula_em_indice_par_conta():
    # 'A' no índice 0 é par -> conta
    assert count_upper('AB') == 1


def test_r1_vogal_no_indice_1_isolada_nao_conta():
    assert count_upper('bA') == 0


def test_r1_vogal_no_indice_2_conta():
    assert count_upper('bcA') == 1


def test_r1_vogal_no_indice_3_nao_conta():
    assert count_upper('bcdE') == 0


def test_r1_vogais_em_todos_indices_pares_sao_contadas():
    # índices 0, 2, 4 -> todas vogais maiúsculas
    assert count_upper('AEIOU') == 3


def test_r1_vogais_em_todos_indices_impares_nao_sao_contadas():
    # índices 1, 3 -> vogais maiúsculas, ignoradas
    assert count_upper('BEBO') == 0


def test_r1_indice_zero_e_ultimo_par_limite_inferior_e_superior():
    # comprimento 5: índices pares 0, 2, 4 ; índice 4 é o último par
    assert count_upper('AxxxE') == 2


def test_r1_ultimo_indice_impar_nao_conta():
    # comprimento 2: último índice é 1 (ímpar)
    assert count_upper('xA') == 0


def test_r1_ultimo_indice_par_com_comprimento_impar_conta():
    # comprimento 3: último índice 2 (par)
    assert count_upper('xxU') == 1


# ---------------------------------------------------------------------------
# R1 - Comparação "s[i] in 'AEIOU'": apenas maiúsculas e somente vogais
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("vogal_minuscula", ['a', 'e', 'i', 'o', 'u'])
def test_r1_vogal_minuscula_em_indice_par_nao_conta(vogal_minuscula):
    assert count_upper(vogal_minuscula) == 0


@pytest.mark.parametrize("consoante_maiuscula", list("BCDFGHJKLMNPQRSTVWXYZ"))
def test_r1_consoante_maiuscula_em_indice_par_nao_conta(consoante_maiuscula):
    assert count_upper(consoante_maiuscula) == 0


def test_r1_consoantes_maiusculas_em_todos_pares_retorna_0():
    assert count_upper('BCDFG') == 0


def test_r1_digitos_nao_contam():
    assert count_upper('123') == 0


def test_r1_simbolos_nao_contam():
    assert count_upper('!@#') == 0


def test_r1_espaco_em_indice_par_nao_conta():
    assert count_upper(' A ') == 0


def test_r1_string_com_mistura_de_tipos_em_posicoes_pares():
    # índices: 0='A'(conta) 1='b' 2='1'(não) 3='E'(ímpar) 4='I'(conta)
    assert count_upper('Ab1EI') == 2


def test_r1_vogal_acentuada_maiuscula_nao_conta():
    # 'Á' não está em "AEIOU"
    assert count_upper('Á') == 0


# ---------------------------------------------------------------------------
# R1 - Entradas repetidas e strings longas
# ---------------------------------------------------------------------------

def test_r1_todas_vogais_maiusculas_string_longa():
    s = 'A' * 100
    # 100 caracteres -> 50 índices pares
    assert count_upper(s) == 50


def test_r1_vogais_maiusculas_apenas_em_impares_string_longa():
    s = 'aA' * 50  # 'A' sempre em índice ímpar
    assert count_upper(s) == 0


def test_r1_padrao_alternado_pares_maiusculos():
    s = 'AaAaAa'  # índices pares: 0,2,4 = 'A'
    assert count_upper(s) == 3


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual: a função não valida tipo)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        count_upper(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        count_upper(123)


def test_r1_entrada_lista_de_caracteres_funciona():
    # len() e indexação funcionam em listas; 'A' em índice 0 conta
    assert count_upper(['A', 'b', 'E']) == 2
