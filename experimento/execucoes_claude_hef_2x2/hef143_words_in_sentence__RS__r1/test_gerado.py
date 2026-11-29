import pytest
from alvo import words_in_sentence


# R1 - Retorna apenas as palavras cujo comprimento é primo, preservando a ordem original.
# Caminhos do código:
#   - len(word) == 1 -> flg = 1 (palavra descartada, a menos que len == 2, impossível aqui)
#   - laço range(2, len(word)) com len(word) % i == 0 -> flg = 1 (composto)
#   - flg == 0 ou len(word) == 2 -> palavra incluída
#   - sentence.split() com múltiplos espaços / vazio


def test_r1_exemplo_1_docstring():
    assert words_in_sentence("This is a test") == "is"


def test_r1_exemplo_2_docstring():
    assert words_in_sentence("lets go for swimming") == "go for"


def test_r1_preserva_ordem_original():
    # "ab" (2), "abc" (3), "abcde" (5) são primos; ordem deve ser mantida
    assert words_in_sentence("abcde ab abc") == "abcde ab abc"


def test_r1_ordem_invertida_mantem_ordem_da_entrada():
    assert words_in_sentence("abc ab abcde") == "abc ab abcde"


def test_r1_todas_palavras_compostas_retorna_string_vazia():
    # len 4, 6, 8, 9 são compostos
    assert words_in_sentence("abcd abcdef abcdefgh abcdefghi") == ""


def test_r1_palavra_unica_de_comprimento_primo():
    assert words_in_sentence("hello") == "hello"


def test_r1_palavra_unica_de_comprimento_composto():
    assert words_in_sentence("abcd") == ""


def test_r1_entrada_com_uma_unica_letra_descartada():
    # len == 1 -> flg = 1 e len != 2 -> descartada
    assert words_in_sentence("a") == ""


def test_r1_entrada_com_uma_unica_letra_entre_primos():
    assert words_in_sentence("ab a abc") == "ab abc"


# Valores-limite do laço range(2, len(word)) e do teste len(word) == 2


def test_r1_limite_comprimento_2_primo_incluido_pelo_or():
    # len == 2: range(2,2) vazio, flg == 0 -> incluída
    assert words_in_sentence("ab") == "ab"


def test_r1_limite_comprimento_3_primo():
    # range(2,3) = [2]; 3 % 2 != 0 -> flg 0 -> incluída
    assert words_in_sentence("abc") == "abc"


def test_r1_limite_comprimento_4_composto():
    # range(2,4) = [2,3]; 4 % 2 == 0 -> flg 1 -> descartada
    assert words_in_sentence("abcd") == ""


def test_r1_limite_comprimento_5_primo():
    # range(2,5) = [2,3,4]; nenhum divide 5 -> incluída
    assert words_in_sentence("abcde") == "abcde"


def test_r1_limite_comprimento_6_composto_divisivel_por_2():
    assert words_in_sentence("abcdef") == ""


def test_r1_limite_comprimento_9_composto_divisivel_por_3():
    # range(2,9) inclui 3; 9 % 3 == 0 -> descartada
    assert words_in_sentence("abcdefghi") == ""


def test_r1_limite_comprimento_7_primo():
    assert words_in_sentence("abcdefg") == "abcdefg"


def test_r1_limite_comprimento_11_primo():
    assert words_in_sentence("abcdefghijk") == "abcdefghijk"


def test_r1_limite_comprimento_25_composto_quadrado():
    # 5 divide 25
    assert words_in_sentence("a" * 25) == ""


def test_r1_limite_comprimento_49_composto_quadrado_de_primo():
    # 7 divide 49
    assert words_in_sentence("a" * 49) == ""


def test_r1_limite_comprimento_1_palavra_isolada_descartada():
    assert words_in_sentence("x") == ""


def test_r1_limite_comprimento_2_mesmo_entre_compostos():
    assert words_in_sentence("abcd ab abcdef") == "ab"


# Espaços e separadores: str.split() sem argumento


def test_r1_multiplos_espacos_entre_palavras_sao_colapsados():
    assert words_in_sentence("ab    abc") == "ab abc"


def test_r1_espacos_no_inicio_e_fim_sao_ignorados():
    assert words_in_sentence("   ab abc   ") == "ab abc"


def test_r1_tabs_e_quebras_de_linha_como_separadores():
    assert words_in_sentence("ab\tabc\nabcde") == "ab abc abcde"


def test_r1_somente_espacos_retorna_string_vazia():
    assert words_in_sentence("     ") == ""


def test_r1_string_vazia_retorna_string_vazia():
    # Fora das constraints (len >= 1), mas o código atual retorna ""
    assert words_in_sentence("") == ""


# Entradas com letras maiúsculas e minúsculas (comprimento independe de caixa)


def test_r1_maiusculas_e_minusculas_nao_alteram_comprimento():
    assert words_in_sentence("ABC def GHIJ") == "ABC def"


def test_r1_mistura_de_caixa_preserva_palavra_original():
    assert words_in_sentence("AbCdE") == "AbCdE"


# Entradas com mais de uma palavra de comprimento composto e primo intercaladas


def test_r1_mistura_primos_e_compostos_intercalados():
    # 2 (ok), 4 (x), 3 (ok), 6 (x), 5 (ok)
    assert words_in_sentence("ab abcd abc abcdef abcde") == "ab abc abcde"


def test_r1_palavras_de_comprimento_primo_consecutivas():
    assert words_in_sentence("ab abc abcde abcdefg") == "ab abc abcde abcdefg"


def test_r1_entrada_no_limite_maximo_de_palavras_primas():
    sentence = " ".join(["ab"] * 50)
    assert words_in_sentence(sentence) == sentence


def test_r1_entrada_de_tamanho_maximo_100_caracteres_sem_palavras_primas():
    sentence = "abcd " * 19 + "abcd"  # 19*5 + 4 = 99 caracteres, todas compostas
    assert words_in_sentence(sentence) == ""


def test_r1_entrada_de_tamanho_maximo_100_caracteres_com_palavra_prima():
    sentence = "a" * 97 + " ab"  # 97 + 1 + 2 = 100 caracteres
    assert words_in_sentence(sentence) == "ab"


# Entradas inválidas (fora das constraints; comportamento atual)


def test_r1_entrada_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        words_in_sentence(None)


def test_r1_entrada_inteira_levanta_attribute_error():
    with pytest.raises(AttributeError):
        words_in_sentence(123)


def test_r1_entrada_lista_levanta_attribute_error():
    with pytest.raises(AttributeError):
        words_in_sentence(["ab", "abc"])


def test_r1_caracteres_nao_alfabeticos_sao_tratados_como_parte_da_palavra():
    # Constraint diz "only letters"; código apenas conta comprimento
    assert words_in_sentence("a1 b2c") == "a1 b2c"


def test_r1_pontuacao_conta_no_comprimento_da_palavra():
    # "hi!" tem comprimento 3 (primo) -> incluída com a pontuação
    assert words_in_sentence("hi! no.") == "hi!"
