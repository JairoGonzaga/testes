import pytest

from alvo import remove_vowels


# ---------------------------------------------------------------------------
# R1 — Remove vogais (a, e, i, o, u) de qualquer caixa, mantendo os demais
# caracteres na ordem original.
# ---------------------------------------------------------------------------


def test_r1_string_vazia_retorna_string_vazia():
    assert remove_vowels('') == ''


def test_r1_exemplo_com_quebra_de_linha_preserva_newline():
    assert remove_vowels("abcdef\nghijklm") == 'bcdf\nghjklm'


def test_r1_remove_vogais_minusculas_de_palavra_simples():
    assert remove_vowels('abcdef') == 'bcdf'


def test_r1_string_somente_vogais_retorna_vazia():
    assert remove_vowels('aaaaa') == ''


def test_r1_mistura_de_caixas_remove_maiusculas_e_minusculas():
    assert remove_vowels('aaBAA') == 'B'


def test_r1_string_sem_vogais_permanece_inalterada():
    assert remove_vowels('zbcd') == 'zbcd'


# ---------------------------------------------------------------------------
# R1 — Cada vogal individual (cobre cada item da lista de comparação).
# ---------------------------------------------------------------------------


@pytest.mark.parametrize('vogal', ['a', 'e', 'i', 'o', 'u'])
def test_r1_cada_vogal_minuscula_e_removida(vogal):
    assert remove_vowels(vogal) == ''


@pytest.mark.parametrize('vogal', ['A', 'E', 'I', 'O', 'U'])
def test_r1_cada_vogal_maiuscula_e_removida(vogal):
    assert remove_vowels(vogal) == ''


@pytest.mark.parametrize('consoante', ['b', 'c', 'd', 'f', 'y', 'z'])
def test_r1_consoante_minuscula_e_preservada(consoante):
    assert remove_vowels(consoante) == consoante


@pytest.mark.parametrize('consoante', ['B', 'C', 'D', 'F', 'Y', 'Z'])
def test_r1_consoante_maiuscula_e_preservada(consoante):
    assert remove_vowels(consoante) == consoante


# ---------------------------------------------------------------------------
# R1 — Valores-limite de caracteres próximos às vogais no código ASCII
# (a comparação usa .lower() e uma lista; caracteres vizinhos não devem ser
# removidos por engano).
# ---------------------------------------------------------------------------


@pytest.mark.parametrize('caractere', ['`', '{', '@', '[', 'Z', 'z'])
def test_r1_caracteres_vizinhos_da_faixa_ascii_nao_sao_removidos(caractere):
    assert remove_vowels(caractere) == caractere


def test_r1_letra_y_nao_e_tratada_como_vogal():
    assert remove_vowels('yY') == 'yY'


# ---------------------------------------------------------------------------
# R1 — Preservação de caracteres não alfabéticos: dígitos, espaços, pontuação,
# quebras de linha e Unicode não-vogal.
# ---------------------------------------------------------------------------


def test_r1_digitos_sao_preservados():
    assert remove_vowels('0123456789') == '0123456789'


def test_r1_espacos_e_pontuacao_sao_preservados():
    assert remove_vowels('a b, c! d?') == ' b, c! d?'


def test_r1_multiplas_quebras_de_linha_sao_preservadas():
    assert remove_vowels('a\n\ne\n') == '\n\n\n'


def test_r1_tabulacao_e_preservada():
    assert remove_vowels('a\tb') == '\tb'


def test_r1_caracteres_unicode_nao_vogais_sao_preservados():
    assert remove_vowels('ção') == 'çã'.replace('ã', 'ã')  # 'ç','ã' não estão na lista


def test_r1_caracteres_acentuados_nao_sao_removidos():
    assert remove_vowels('áéíóú') == 'áéíóú'


# ---------------------------------------------------------------------------
# R1 — Ordem e posição: a remoção não altera a ordem dos demais caracteres.
# ---------------------------------------------------------------------------




def test_r1_vogal_no_inicio_e_no_fim_sao_removidas():
    assert remove_vowels('abcdea') == 'bcd'


def test_r1_texto_longo_misto():
    assert remove_vowels('Hello World, Python 3.12!') == 'Hll Wrld, Pythn 3.12!'


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas: o código itera sobre o argumento, então não-strings
# iteráveis produzem resultados específicos, e não-iteráveis levantam TypeError.
# ---------------------------------------------------------------------------


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        remove_vowels(None)


def test_r1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        remove_vowels(123)


def test_r1_lista_de_strings_de_um_caractere_retorna_lista_filtrada_unida():
    # Itera sobre os elementos da lista; "".join recebe os sobreviventes.
    assert remove_vowels(['a', 'b', 'e', 'c']) == 'bc'


def test_r1_lista_de_strings_multi_caractere_nao_remove_vogais_internas():
    # 'ab' não está na lista de vogais, portanto é preservado como elemento.
    assert remove_vowels(['ab', 'e']) == 'ab'


def test_r1_lista_vazia_retorna_string_vazia():
    assert remove_vowels([]) == ''


