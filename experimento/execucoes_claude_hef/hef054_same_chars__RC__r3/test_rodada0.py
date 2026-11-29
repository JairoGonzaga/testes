import pytest

from alvo import same_chars


# R1 — Duas palavras têm os mesmos caracteres (comparação por conjunto de caracteres distintos).

# --- Exemplos da docstring (R1) ---

def test_r1_docstring_exemplo_1_true():
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc') is True


def test_r1_docstring_exemplo_2_true():
    assert same_chars('abcd', 'dddddddabc') is True


def test_r1_docstring_exemplo_3_true_ordem_invertida():
    assert same_chars('dddddddabc', 'abcd') is True


def test_r1_docstring_exemplo_4_false_caractere_extra_em_s0():
    assert same_chars('eabcd', 'dddddddabc') is False


def test_r1_docstring_exemplo_5_false_caractere_extra_em_s1():
    assert same_chars('abcd', 'dddddddabce') is False


def test_r1_docstring_exemplo_6_false_contagem_de_repeticao_nao_importa_mas_conjunto_difere():
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddddabc') is False


# --- Valores-limite e casos de caminho (R1) ---

def test_r1_ambas_vazias_retorna_true():
    # set('') == set('') -> True
    assert same_chars('', '') is True


def test_r1_uma_vazia_outra_nao_retorna_false():
    assert same_chars('', 'a') is False


def test_r1_uma_nao_vazia_outra_vazia_retorna_false():
    assert same_chars('a', '') is False


def test_r1_um_caractere_iguais_retorna_true():
    assert same_chars('a', 'a') is True


def test_r1_um_caractere_diferentes_retorna_false():
    assert same_chars('a', 'b') is False


def test_r1_mesma_string_retorna_true():
    assert same_chars('abc', 'abc') is True


def test_r1_identicas_com_repeticoes_retorna_true():
    assert same_chars('aaabbb', 'aaabbb') is True


def test_r1_repeticao_nao_altera_conjunto_retorna_true():
    # 'ab' e 'aabbb' têm o mesmo conjunto {'a', 'b'}
    assert same_chars('ab', 'aabbb') is True


def test_r1_mesmo_conjunto_ordem_diferente_retorna_true():
    assert same_chars('abc', 'cba') is True


def test_r1_caractere_faltando_em_s1_retorna_false():
    # s0 tem 'c' e s1 não
    assert same_chars('abc', 'ab') is False


def test_r1_caractere_faltando_em_s0_retorna_false():
    assert same_chars('ab', 'abc') is False


def test_r1_diferenca_de_maiusculas_minusculas_retorna_false():
    # comparação é sensível a caixa
    assert same_chars('abc', 'ABC') is False


def test_r1_caracteres_com_maiuscula_iguais_retorna_true():
    assert same_chars('aBc', 'cBa') is True


def test_r1_caracteres_especiais_iguais_retorna_true():
    assert same_chars('a-b_c!', '!c_b-a') is True


def test_r1_espaco_conta_como_caractere_retorna_false_se_so_em_um_lado():
    assert same_chars('a b', 'ab') is False


def test_r1_espaco_conta_como_caractere_retorna_true_se_em_ambos():
    assert same_chars('a b', 'b a') is True


def test_r1_unicode_iguais_retorna_true():
    assert same_chars('çãé', 'éçã') is True


def test_r1_unicode_diferentes_retorna_false():
    assert same_chars('çã', 'çá') is False


def test_r1_digitos_iguais_retorna_true():
    assert same_chars('12345', '54321') is True


def test_r1_digitos_diferentes_retorna_false():
    assert same_chars('1234', '12345') is False


def test_r1_retorno_e_booleano():
    assert isinstance(same_chars('a', 'a'), bool)
    assert isinstance(same_chars('a', 'b'), bool)


# --- Entradas inválidas (o código não as trata explicitamente) ---

def test_r1_entrada_none_em_s0_levanta_typeerror():
    # set(None) levanta TypeError
    with pytest.raises(TypeError):
        same_chars(None, 'abc')


def test_r1_entrada_none_em_s1_levanta_typeerror():
    with pytest.raises(TypeError):
        same_chars('abc', None)


def test_r1_entrada_inteiro_levanta_typeerror():
    # set(123) levanta TypeError
    with pytest.raises(TypeError):
        same_chars(123, 'abc')


def test_r1_entrada_inteiro_em_s1_levanta_typeerror():
    with pytest.raises(TypeError):
        same_chars('abc', 123)


def test_r1_ambas_none_levanta_typeerror():
    with pytest.raises(TypeError):
        same_chars(None, None)
