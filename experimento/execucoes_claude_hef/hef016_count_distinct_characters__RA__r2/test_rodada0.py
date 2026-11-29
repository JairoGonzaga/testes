import pytest

from alvo import count_distinct_characters


# R1 — Contagem de caracteres distintos, ignorando maiúsculas/minúsculas.


def test_r1_docstring_exemplo_xyzXYZ():
    # Exemplo da docstring: 'x','y','z' aparecem em caixa alta e baixa -> 3 distintos.
    assert count_distinct_characters('xyzXYZ') == 3


def test_r1_docstring_exemplo_jerry():
    # Exemplo da docstring: 'j','e','r','y' -> 4 distintos (o 'r' repetido conta uma vez).
    assert count_distinct_characters('Jerry') == 4


def test_r1_string_vazia_retorna_zero():
    # Caminho sem caracteres: conjunto vazio.
    assert count_distinct_characters('') == 0


def test_r1_um_unico_caractere_retorna_um():
    # Menor entrada não vazia.
    assert count_distinct_characters('a') == 1


def test_r1_um_unico_caractere_maiusculo_retorna_um():
    # Caixa é normalizada antes de contar.
    assert count_distinct_characters('A') == 1


def test_r1_mesmo_caractere_repetido_retorna_um():
    assert count_distinct_characters('aaaaaa') == 1


def test_r1_caixa_mista_do_mesmo_caractere_conta_como_um():
    # 'a' e 'A' são o mesmo caractere para a contagem.
    assert count_distinct_characters('aA') == 1


def test_r1_todas_maiusculas_e_minusculas_iguais():
    assert count_distinct_characters('ABCabc') == 3


def test_r1_todos_caracteres_distintos_minusculos():
    assert count_distinct_characters('abcdef') == 6


def test_r1_todos_caracteres_distintos_maiusculos():
    assert count_distinct_characters('ABCDEF') == 6


def test_r1_alfabeto_completo_minusculo_retorna_26():
    assert count_distinct_characters('abcdefghijklmnopqrstuvwxyz') == 26


def test_r1_alfabeto_completo_maiusculo_retorna_26():
    assert count_distinct_characters('ABCDEFGHIJKLMNOPQRSTUVWXYZ') == 26


def test_r1_alfabeto_misto_caixa_retorna_26():
    assert count_distinct_characters('aBcDeFgHiJkLmNoPqRsTuVwXyZ') == 26


def test_r1_digitos_contam_como_caracteres():
    assert count_distinct_characters('0123456789') == 10


def test_r1_digitos_repetidos_contam_uma_vez():
    assert count_distinct_characters('1122334455') == 5


def test_r1_espacos_contam_como_caractere_distinto():
    # Espaço é um caractere como qualquer outro.
    assert count_distinct_characters('a b') == 3


def test_r1_apenas_espacos_retorna_um():
    assert count_distinct_characters('   ') == 1


def test_r1_pontuacao_conta_como_caractere():
    assert count_distinct_characters('!?.,!?') == 4


def test_r1_mistura_letras_digitos_e_simbolos():
    # 'a','A' -> 'a'; '1'; '!'; '@' -> 4 distintos.
    assert count_distinct_characters('aA1!@a') == 4


def test_r1_caracteres_nao_ascii_sao_contados():
    # Acentos e letras não latinas também são caracteres distintos.
    assert count_distinct_characters('ção') == 3


def test_r1_caixa_de_letras_acentuadas_e_normalizada():
    # str.lower() normaliza 'Ç' para 'ç' e 'É' para 'é'.
    assert count_distinct_characters('ÇçÉé') == 2


def test_r1_caractere_unicode_de_outro_alfabeto():
    # Grego: 'Σ' -> 'σ' pelo lower(); 'σ' já minúsculo. Ambos viram o mesmo.
    assert count_distinct_characters('Σσ') == 1


def test_r1_resultado_e_inteiro():
    resultado = count_distinct_characters('Jerry')
    assert isinstance(resultado, int)


def test_r1_entrada_nao_string_levanta_attribute_error():
    # A implementação chama .lower(); entradas que não são str falham.
    with pytest.raises(AttributeError):
        count_distinct_characters(None)


def test_r1_entrada_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        count_distinct_characters(123)


def test_r1_entrada_lista_levanta_attribute_error():
    with pytest.raises(AttributeError):
        count_distinct_characters(['a', 'b'])
