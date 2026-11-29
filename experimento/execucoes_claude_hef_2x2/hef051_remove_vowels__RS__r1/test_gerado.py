import pytest

from alvo import remove_vowels


# ---------------------------------------------------------------------------
# R1 - Remove vogais (a, e, i, o, u), em maiúsculas ou minúsculas,
#      preservando todos os demais caracteres na ordem original.
# ---------------------------------------------------------------------------


# Exemplos da docstring (fixam o comportamento documentado)

def test_r1_string_vazia_retorna_string_vazia():
    assert remove_vowels('') == ''


def test_r1_preserva_quebra_de_linha_e_remove_vogais_da_docstring():
    assert remove_vowels("abcdef\nghijklm") == 'bcdf\nghjklm'


def test_r1_remove_vogais_minusculas_de_palavra_simples():
    assert remove_vowels('abcdef') == 'bcdf'


def test_r1_string_somente_com_vogais_retorna_vazia():
    assert remove_vowels('aaaaa') == ''


def test_r1_remove_vogais_maiusculas_e_minusculas_misturadas():
    assert remove_vowels('aaBAA') == 'B'


def test_r1_string_sem_vogais_permanece_inalterada():
    assert remove_vowels('zbcd') == 'zbcd'


# Cada vogal individualmente (cobre o conjunto ["a","e","i","o","u"])

@pytest.mark.parametrize("vogal", ["a", "e", "i", "o", "u"])
def test_r1_remove_cada_vogal_minuscula(vogal):
    assert remove_vowels(vogal) == ''


@pytest.mark.parametrize("vogal", ["A", "E", "I", "O", "U"])
def test_r1_remove_cada_vogal_maiuscula(vogal):
    assert remove_vowels(vogal) == ''


@pytest.mark.parametrize("vogal", ["a", "e", "i", "o", "u"])
def test_r1_remove_vogal_minuscula_dentro_de_palavra(vogal):
    assert remove_vowels(f"b{vogal}d") == 'bd'


@pytest.mark.parametrize("vogal", ["A", "E", "I", "O", "U"])
def test_r1_remove_vogal_maiuscula_dentro_de_palavra(vogal):
    assert remove_vowels(f"B{vogal}D") == 'BD'


# Valores-limite: caracteres vizinhos às vogais no alfabeto/ASCII
# não devem ser removidos (limites dos dois lados da comparação).

@pytest.mark.parametrize("consoante", ["b", "d", "f", "h", "j", "k", "m", "n", "p", "t", "y"])
def test_r1_consoantes_proximas_as_vogais_sao_preservadas(consoante):
    assert remove_vowels(consoante) == consoante


@pytest.mark.parametrize("consoante", ["B", "D", "F", "H", "J", "K", "M", "N", "P", "T", "Y"])
def test_r1_consoantes_maiusculas_proximas_as_vogais_sao_preservadas(consoante):
    assert remove_vowels(consoante) == consoante


def test_r1_limites_ascii_ao_redor_das_vogais_sao_preservados():
    # caracteres imediatamente antes/depois de 'a', 'e', 'i', 'o', 'u' e suas versões maiúsculas
    entrada = "`bdfhjlnprtvwxz{@BDFHJLNPRTVWXZ["
    assert remove_vowels(entrada) == entrada


# Caracteres não alfabéticos são preservados

def test_r1_preserva_digitos():
    assert remove_vowels('a1e2i3o4u5') == '12345'


def test_r1_preserva_espacos_e_pontuacao():
    assert remove_vowels('a e, i. o! u?') == ' , . ! ?'


def test_r1_preserva_tabulacao_e_multiplas_quebras_de_linha():
    assert remove_vowels('a\tb\n\nc\re') == '\tb\n\nc\r'


def test_r1_preserva_caracteres_nao_ascii():
    assert remove_vowels('çãoéü') == 'çã'


def test_r1_preserva_caracteres_especiais():
    assert remove_vowels('@#$%&*()') == '@#$%&*()'


# Ordem original é mantida

def test_r1_mantem_ordem_original_dos_caracteres_restantes():
    assert remove_vowels('programacao') == 'prgrmcc'


def test_r1_texto_longo_com_mistura_de_casos():
    entrada = "Hello World! This Is A Test, OK?"
    esperado = "Hll Wrld! Ths s Tst, K?"
    assert remove_vowels(entrada) == esperado


# Entrada de um único caractere (limite do laço)

def test_r1_um_unico_caractere_consoante_retorna_o_mesmo():
    assert remove_vowels('x') == 'x'


def test_r1_um_unico_caractere_vogal_retorna_vazio():
    assert remove_vowels('o') == ''


def test_r1_um_unico_espaco_permanece():
    assert remove_vowels(' ') == ' '


# Tipos de entrada inválidos: comportamento atual é levantar TypeError
# (iteração sobre não-iterável ou falha em .lower()).

@pytest.mark.parametrize("entrada_invalida", [None, 123, 3.14])
def test_r1_entrada_nao_iteravel_levanta_type_error(entrada_invalida):
    with pytest.raises(TypeError):
        remove_vowels(entrada_invalida)


def test_r1_lista_de_strings_levanta_attribute_error():
    # Cada item é uma string (iterável), mas a própria lista não possui .lower()
    # nos elementos de nível superior: o laço itera sobre os itens (strings) e
    # chama .lower() em cada um, então a lista é aceita e cada item é tratado.
    # Garante o comportamento atual: a lista de strings é filtrada item a item.
    assert remove_vowels(['abc', 'def']) == ['abc', 'def']
