import pytest
from alvo import prime_length


# R1 — Retorna True se o comprimento da string for primo, False caso contrário.
# Exemplos da docstring


def test_r1_exemplo_hello_comprimento_5_primo():
    assert prime_length('Hello') is True


def test_r1_exemplo_abcdcba_comprimento_7_primo():
    assert prime_length('abcdcba') is True


def test_r1_exemplo_kittens_comprimento_7_primo():
    assert prime_length('kittens') is True


def test_r1_exemplo_orange_comprimento_6_nao_primo():
    assert prime_length('orange') is False


# R1 — Caminho: l == 0 (string vazia) -> False


def test_r1_string_vazia_retorna_false():
    assert prime_length('') is False


# R1 — Caminho: l == 1 (valor-limite inferior do if) -> False


def test_r1_comprimento_1_retorna_false():
    assert prime_length('a') is False


# R1 — Valor-limite: l == 2 (menor primo; laço range(2, 2) vazio) -> True


def test_r1_comprimento_2_menor_primo_retorna_true():
    assert prime_length('ab') is True


# R1 — Valor-limite: l == 3 (primo; laço range(2, 3) testa só i=2) -> True


def test_r1_comprimento_3_primo_retorna_true():
    assert prime_length('abc') is True


# R1 — Valor-limite: l == 4 (menor composto par; i=2 divide) -> False


def test_r1_comprimento_4_composto_retorna_false():
    assert prime_length('abcd') is False


# R1 — Caminho: l divisível pelo primeiro divisor testado (i == 2) -> False


def test_r1_comprimento_6_divisivel_por_2_retorna_false():
    assert prime_length('abcdef') is False


# R1 — Caminho: divisor ímpar encontrado no laço (i > 2) -> False


def test_r1_comprimento_9_divisivel_por_3_retorna_false():
    assert prime_length('abcdefghi') is False


def test_r1_comprimento_25_divisivel_por_5_retorna_false():
    assert prime_length('a' * 25) is False


def test_r1_comprimento_49_quadrado_de_primo_retorna_false():
    assert prime_length('a' * 49) is False


# R1 — Caminho: laço percorre todo o range sem divisor -> True (primos maiores)


def test_r1_comprimento_11_primo_retorna_true():
    assert prime_length('a' * 11) is True


def test_r1_comprimento_13_primo_retorna_true():
    assert prime_length('a' * 13) is True


def test_r1_comprimento_97_primo_retorna_true():
    assert prime_length('a' * 97) is True


# R1 — Valores-limite em torno de primos e compostos vizinhos


def test_r1_comprimento_8_composto_retorna_false():
    assert prime_length('a' * 8) is False


def test_r1_comprimento_10_composto_retorna_false():
    assert prime_length('a' * 10) is False


def test_r1_comprimento_12_composto_retorna_false():
    assert prime_length('a' * 12) is False


def test_r1_comprimento_15_divisivel_por_3_e_5_retorna_false():
    assert prime_length('a' * 15) is False


def test_r1_comprimento_100_composto_retorna_false():
    assert prime_length('a' * 100) is False


# R1 — Tipo de retorno: sempre bool (is True / is False verifica o objeto exato)


@pytest.mark.parametrize("texto, esperado", [
    ('', False),
    ('a', False),
    ('ab', True),
    ('abc', True),
    ('abcd', False),
    ('abcde', True),
    ('abcdef', False),
    ('abcdefg', True),
    ('abcdefgh', False),
    ('Hello', True),
    ('abcdcba', True),
    ('kittens', True),
    ('orange', False),
])
def test_r1_parametrizado_tabela_de_comprimentos(texto, esperado):
    resultado = prime_length(texto)
    assert isinstance(resultado, bool)
    assert resultado is esperado


# R1 — Entradas com espaços e caracteres especiais contam pelo comprimento


def test_r1_string_com_espacos_conta_todos_caracteres():
    # 'a b c' tem comprimento 5 (primo)
    assert prime_length('a b c') is True


def test_r1_string_com_caracteres_especiais_comprimento_composto():
    # '!@#$' tem comprimento 4 (composto)
    assert prime_length('!@#$') is False


def test_r1_string_unicode_conta_codepoints():
    # 'ção' tem comprimento 3 (primo)
    assert prime_length('ção') is True


# R1 — Entradas inválidas: o código não as trata explicitamente.
# len() sobre None levanta TypeError; sobre inteiros também.


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        prime_length(None)


def test_r1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        prime_length(5)
