import pytest

from alvo import remove_vowels


# ---------------------------------------------------------------------------
# R1 - Comportamento descrito na docstring (remove vogais, case-insensitive)
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_string_vazia():
    assert remove_vowels('') == ''


def test_r1_quebra_de_linha_e_preservada():
    assert remove_vowels("abcdef\nghijklm") == 'bcdf\nghjklm'


def test_r1_remove_vogais_minusculas_de_palavra_simples():
    assert remove_vowels('abcdef') == 'bcdf'


def test_r1_string_composta_so_de_vogais_retorna_vazia():
    assert remove_vowels('aaaaa') == ''


def test_r1_remove_vogais_maiusculas_e_minusculas_mantendo_consoantes():
    assert remove_vowels('aaBAA') == 'B'


def test_r1_string_sem_vogais_permanece_inalterada():
    assert remove_vowels('zbcd') == 'zbcd'


# ---------------------------------------------------------------------------
# R1 - Caminhos do filtro: cada vogal, em ambos os casos (lower() cobre maiúsculas)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("vogal", ["a", "e", "i", "o", "u"])
def test_r1_cada_vogal_minuscula_e_removida(vogal):
    assert remove_vowels(vogal) == ''


@pytest.mark.parametrize("vogal", ["A", "E", "I", "O", "U"])
def test_r1_cada_vogal_maiuscula_e_removida(vogal):
    assert remove_vowels(vogal) == ''


@pytest.mark.parametrize("vogal", ["A", "E", "I", "O", "U"])
def test_r1_vogal_maiuscula_removida_em_contexto(vogal):
    assert remove_vowels(f"b{vogal}d") == 'bd'


# ---------------------------------------------------------------------------
# R1 - Valores-limite: caracteres vizinhos às vogais no alfabeto/ASCII
# (não devem ser removidos, pois não estão em ["a","e","i","o","u"])
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("consoante", ["b", "d", "f", "h", "j", "n", "p", "t", "v", "y", "z"])
def test_r1_consoantes_proximas_as_vogais_sao_mantidas(consoante):
    assert remove_vowels(consoante) == consoante


@pytest.mark.parametrize("consoante", ["B", "D", "F", "H", "J", "N", "P", "T", "V", "Y", "Z"])
def test_r1_consoantes_maiusculas_sao_mantidas(consoante):
    assert remove_vowels(consoante) == consoante


def test_r1_y_nao_e_tratado_como_vogal():
    assert remove_vowels('yY') == 'yY'


# ---------------------------------------------------------------------------
# R1 - Caracteres não alfabéticos e não vogais são preservados
# ---------------------------------------------------------------------------

def test_r1_digitos_e_pontuacao_sao_preservados():
    assert remove_vowels('a1,b.2!e') == '1,b.2!'


def test_r1_espacos_sao_preservados():
    assert remove_vowels('a b e c') == ' b  c'


def test_r1_tab_e_retorno_de_carro_sao_preservados():
    assert remove_vowels('a\tb\re') == '\tb\r'


# ---------------------------------------------------------------------------
# R1 - Caracteres acentuados e não-ASCII não são vogais para o código atual
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("char", ["á", "é", "í", "ó", "ú", "ã", "ç", "ñ"])
def test_r1_vogais_acentuadas_nao_sao_removidas(char):
    assert remove_vowels(char) == char




# ---------------------------------------------------------------------------
# R1 - Entradas com múltiplas linhas e vogais em posições variadas
# ---------------------------------------------------------------------------

def test_r1_vogal_no_inicio_e_no_fim_da_string():
    assert remove_vowels('abcdeu') == 'bcd'


def test_r1_multiplas_linhas_com_vogais_em_todas():
    assert remove_vowels('a\ne\ni\no\nu') == '\n\n\n\n'




# ---------------------------------------------------------------------------
# R1 - Entradas de tamanho um e strings longas (caminho do laço)
# ---------------------------------------------------------------------------

def test_r1_caractere_unico_consoante_retorna_o_proprio_caractere():
    assert remove_vowels('x') == 'x'


def test_r1_caractere_unico_vogal_retorna_vazio():
    assert remove_vowels('e') == ''


def test_r1_string_longa_mista_mantem_apenas_consoantes_e_nao_vogais():
    entrada = 'aeiouAEIOUbcdfgBCDFG0123456789'
    assert remove_vowels(entrada) == 'bcdfgBCDFG0123456789'


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas: o código itera sobre o argumento, então não-strings
# podem gerar comportamento específico (lista de caracteres/itens filtrados)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        remove_vowels(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        remove_vowels(123)


def test_r1_lista_de_strings_com_vogais_retorna_erro_de_join():
    # "".join exige itens do tipo str; a lista já filtrada contém strings,
    # mas s.lower() em não-string falha antes disso se o item não for str.
    with pytest.raises(AttributeError):
        remove_vowels(['a', 2, 'b'])
