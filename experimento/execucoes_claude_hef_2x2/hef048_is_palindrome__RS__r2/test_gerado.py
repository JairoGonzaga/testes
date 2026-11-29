import pytest

from alvo import is_palindrome


# R1 — Verifica se a string fornecida é um palíndromo (docstring HumanEval)


def test_r1_docstring_string_vazia_retorna_true():
    assert is_palindrome('') is True


def test_r1_docstring_palindromo_de_3_caracteres_retorna_true():
    assert is_palindrome('aba') is True


def test_r1_docstring_todos_caracteres_iguais_retorna_true():
    assert is_palindrome('aaaaa') is True


def test_r1_docstring_nao_palindromo_retorna_false():
    assert is_palindrome('zbcd') is False


# R1 — Caminhos do laço e do if (comparação text[i] != text[len-1-i])


def test_r1_um_caractere_retorna_true():
    # laço executa uma vez: i=0 compara o caractere consigo mesmo
    assert is_palindrome('a') is True


def test_r1_dois_caracteres_iguais_retorna_true():
    assert is_palindrome('aa') is True


def test_r1_dois_caracteres_diferentes_retorna_false():
    # primeira comparação já falha (i=0), retorno antecipado False
    assert is_palindrome('ab') is False


def test_r1_diferenca_no_primeiro_caractere_retorna_false():
    assert is_palindrome('abca') is False


def test_r1_diferenca_no_ultimo_caractere_retorna_false():
    assert is_palindrome('abcb') is False


def test_r1_diferenca_no_meio_de_string_impar_retorna_false():
    # i percorre até a metade; mismatch no centro é ignorado pois compara consigo mesmo
    # aqui a falha ocorre em i=1: 'b' != 'c'
    assert is_palindrome('abcda') is False


def test_r1_palindromo_par_de_4_caracteres_retorna_true():
    assert is_palindrome('abba') is True


def test_r1_palindromo_impar_de_5_caracteres_retorna_true():
    assert is_palindrome('abcba') is True


def test_r1_palindromo_longo_retorna_true():
    assert is_palindrome('abcdefgfedcba') is True


def test_r1_palindromo_longo_com_mismatch_proximo_ao_centro_retorna_false():
    assert is_palindrome('abcdefgxedcba') is False


def test_r1_mismatch_apenas_no_penultimo_retorna_false():
    assert is_palindrome('abcdeb') is False


def test_r1_palindromo_com_caractere_central_diferente_nao_afeta_resultado():
    # comprimento ímpar: o caractere central é comparado apenas consigo mesmo
    assert is_palindrome('aXa') is True


# R1 — Sensibilidade a maiúsculas/minúsculas e caracteres especiais (comportamento atual)


def test_r1_diferenca_de_caixa_retorna_false():
    assert is_palindrome('Aa') is False


def test_r1_palindromo_com_maiusculas_iguais_retorna_true():
    assert is_palindrome('AbA') is True


def test_r1_espacos_sao_contados_retorna_false():
    # 'a b a' é palíndromo; 'ab ba' não é (espaço não é ignorado)
    assert is_palindrome('ab ba') is False
    assert is_palindrome('a b a') is True


def test_r1_pontuacao_nao_e_ignorada_retorna_false():
    assert is_palindrome('A man, a plan') is False


def test_r1_digitos_palindromo_retorna_true():
    assert is_palindrome('12321') is True


def test_r1_digitos_nao_palindromo_retorna_false():
    assert is_palindrome('12345') is False


def test_r1_caracteres_unicode_palindromo_retorna_true():
    assert is_palindrome('ação oçãa'.replace(' ', '')) is True


def test_r1_caracteres_unicode_nao_palindromo_retorna_false():
    assert is_palindrome('ção') is False


# R1 — Entradas inválidas (o código atual não valida tipo; comportamento fixado)


def test_r1_entrada_none_levanta_type_error():
    # len(None) levanta TypeError antes de qualquer comparação
    with pytest.raises(TypeError):
        is_palindrome(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        is_palindrome(12321)


def test_r1_entrada_lista_palindromica_retorna_true():
    # lista suporta len e indexação; o código não exige str de fato
    assert is_palindrome([1, 2, 1]) is True


def test_r1_entrada_lista_nao_palindromica_retorna_false():
    assert is_palindrome([1, 2, 3]) is False
