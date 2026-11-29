import pytest

from alvo import remove_vowels


# ---------------------------------------------------------------------------
# R1 — Remove vogais (a, e, i, o, u), maiúsculas ou minúsculas, mantendo
#      todos os demais caracteres na ordem original.
# ---------------------------------------------------------------------------


def test_r1_string_vazia_retorna_string_vazia():
    assert remove_vowels('') == ''


def test_r1_exemplo_quebra_de_linha_preservada():
    assert remove_vowels("abcdef\nghijklm") == 'bcdf\nghjklm'


def test_r1_remove_vogais_minusculas_de_palavra_simples():
    assert remove_vowels('abcdef') == 'bcdf'


def test_r1_string_somente_vogais_retorna_vazia():
    assert remove_vowels('aaaaa') == ''


def test_r1_vogais_maiusculas_e_minusculas_removidas_consoante_maiuscula_mantida():
    assert remove_vowels('aaBAA') == 'B'


def test_r1_string_sem_vogais_permanece_inalterada():
    assert remove_vowels('zbcd') == 'zbcd'


# ---------------------------------------------------------------------------
# R1 — Caminhos e valores-limite do laço e da comparação `s.lower() not in`.
# ---------------------------------------------------------------------------


@pytest.mark.parametrize('vogal', ['a', 'e', 'i', 'o', 'u'])
def test_r1_cada_vogal_minuscula_individual_e_removida(vogal):
    assert remove_vowels(vogal) == ''


@pytest.mark.parametrize('vogal', ['A', 'E', 'I', 'O', 'U'])
def test_r1_cada_vogal_maiuscula_individual_e_removida(vogal):
    assert remove_vowels(vogal) == ''


@pytest.mark.parametrize('vogal', ['a', 'e', 'i', 'o', 'u'])
def test_r1_vogal_minuscula_removida_mesmo_em_meio_a_consoantes(vogal):
    assert remove_vowels(f'b{vogal}d') == 'bd'


@pytest.mark.parametrize('vogal', ['A', 'E', 'I', 'O', 'U'])
def test_r1_vogal_maiuscula_removida_mesmo_em_meio_a_consoantes(vogal):
    assert remove_vowels(f'b{vogal}d') == 'bd'


@pytest.mark.parametrize('consoante', ['b', 'c', 'd', 'f', 'y', 'z', 'B', 'Y', 'Z'])
def test_r1_consoantes_minusculas_e_maiusculas_sao_mantidas(consoante):
    assert remove_vowels(consoante) == consoante


@pytest.mark.parametrize('caractere_limite', ['`', '{', '@', '[', 'A' - 'A' if False else '/', ':'])
def test_r1_caracteres_vizinhos_de_vogais_na_tabela_ascii_sao_mantidos(caractere_limite):
    # Caracteres adjacentes a 'a', 'e', 'i', 'o', 'u' na tabela ASCII não são vogais.
    assert remove_vowels(caractere_limite) == caractere_limite


def test_r1_caracteres_nao_alfabeticos_sao_mantidos():
    entrada = '1 2 3 !?.,;:-_()[]{}'
    assert remove_vowels(entrada) == entrada


def test_r1_espacos_e_tabs_sao_mantidos():
    assert remove_vowels('a b\te\tc') == ' b\t\tc'


def test_r1_quebras_de_linha_multiplas_sao_mantidas():
    assert remove_vowels('a\n\ne\n') == '\n\n\n'




def test_r1_vogais_acentuadas_nao_sao_removidas():
    # O código compara apenas as cinco vogais ASCII; acentuadas são mantidas.
    assert remove_vowels('áéíóúàèìòùâêîôûãõ') == 'áéíóúàèìòùâêîôûãõ'


def test_r1_unicode_nao_ascii_sem_vogais_ascii_preservado():
    assert remove_vowels('çñß') == 'çñß'


def test_r1_entrada_com_um_unico_caractere_nao_vogal():
    assert remove_vowels('x') == 'x'


def test_r1_entrada_com_um_unico_caractere_vogal():
    assert remove_vowels('x'.replace('x', 'A')) == ''


def test_r1_vogais_consecutivas_de_tipos_misturados_todas_removidas():
    assert remove_vowels('AeIoUaEiOu') == ''


def test_r1_consoantes_intercaladas_com_vogais_maiusculas_e_minusculas():
    assert remove_vowels('BaCeDiFoGu') == 'BCDFG'


def test_r1_texto_longo_sem_vogais_permanece_identico():
    texto = 'bcdfghjklmnpqrstvwxyz' * 50
    assert remove_vowels(texto) == texto


def test_r1_texto_longo_so_com_vogais_resulta_em_vazio():
    texto = 'aeiouAEIOU' * 50
    assert remove_vowels(texto) == ''


def test_r1_string_com_espacos_somente_preservada():
    assert remove_vowels('   ') == '   '


def test_r1_string_com_apenas_quebra_de_linha_preservada():
    assert remove_vowels('\n') == '\n'


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas: o código itera sobre `text`, portanto tipos não
#      iteráveis de caracteres geram exceção; a fixação do comportamento
#      atual documenta esse contrato.
# ---------------------------------------------------------------------------


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        remove_vowels(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        remove_vowels(123)


def test_r1_entrada_float_levanta_type_error():
    with pytest.raises(TypeError):
        remove_vowels(1.5)




def test_r1_lista_vazia_retorna_string_vazia():
    assert remove_vowels([]) == ''


def test_r1_tupla_com_caracteres_remove_vogais_e_junta_como_string():
    assert remove_vowels(('a', 'b', 'c')) == 'bc'
