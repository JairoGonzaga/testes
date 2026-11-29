import pytest
from alvo import Strongest_Extension


# ---------------------------------------------------------------------------
# R1 - Caso de exemplo da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_slices():
    # 'SErviNGSliCes' tem CAP=8, SM=4 -> força 4 (maior que 'Cheese' e 'StuFfed')
    assert Strongest_Extension(
        "Slices", ["SErviNGSliCes", "Cheese", "StuFfed"]
    ) == "Slices.SErviNGSliCes"


def test_r1_exemplo_docstring_my_class():
    assert Strongest_Extension("my_class", ["AA", "Be", "CC"]) == "my_class.AA"


# ---------------------------------------------------------------------------
# R1 - Cálculo da força: CAP - SM
# ---------------------------------------------------------------------------

def test_r1_forca_somente_maiusculas_vence_minusculas():
    # 'ABC' força 3; 'abc' força -3
    assert Strongest_Extension("C", ["abc", "ABC"]) == "C.ABC"


def test_r1_forca_somente_minusculas_retorna_primeira():
    # força negativa; primeira é a mais forte entre minúsculas (empate -> primeira)
    assert Strongest_Extension("C", ["abc", "de"]) == "C.abc"


def test_r1_forca_cap_menos_sm_com_mistura():
    # 'AAbb' -> CAP=2, SM=2 -> 0 ; 'AAAb' -> CAP=3, SM=1 -> 2 (mais forte)
    assert Strongest_Extension("C", ["AAbb", "AAAb"]) == "C.AAAb"


def test_r1_forca_negativa_escolhe_menos_negativa():
    # 'abcd' -> -4 ; 'abc' -> -3 (mais forte)
    assert Strongest_Extension("C", ["abcd", "abc"]) == "C.abc"


# ---------------------------------------------------------------------------
# R1 - Escolha da mais forte (comparação estrita '>')
# ---------------------------------------------------------------------------

def test_r1_escolhe_extensao_mais_forte_no_meio_da_lista():
    assert Strongest_Extension("C", ["aa", "BBB", "c"]) == "C.BBB"


def test_r1_escolhe_extensao_mais_forte_no_fim_da_lista():
    assert Strongest_Extension("C", ["aa", "b", "CCC"]) == "C.CCC"


# ---------------------------------------------------------------------------
# R1 - Empate: vence a primeira da lista
# ---------------------------------------------------------------------------

def test_r1_empate_retorna_primeira_ocorrencia():
    # 'AA' e 'CC' ambas força 2 -> 'AA' vem primeiro
    assert Strongest_Extension("my_class", ["AA", "Be", "CC"]) == "my_class.AA"


def test_r1_empate_entre_duas_extensoes_iguais_retorna_primeira():
    assert Strongest_Extension("C", ["XY", "XY"]) == "C.XY"


def test_r1_empate_nao_sobrescreve_por_extensao_posterior_igual():
    # 'AB' e 'CD' ambas força 2; 'EF' força 2; deve permanecer 'AB'
    assert Strongest_Extension("C", ["AB", "CD", "EF"]) == "C.AB"


def test_r1_empate_mesma_forca_diferente_contagem_retorna_primeira():
    # 'AAbb' (2-2=0) e 'ab' (0-2=-2) não empatam; 'Bb' (1-1=0) empata com 'AAbb'
    assert Strongest_Extension("C", ["AAbb", "Bb"]) == "C.AAbb"


# ---------------------------------------------------------------------------
# R1 - Valores-limite: elemento único e primeira posição
# ---------------------------------------------------------------------------

def test_r1_lista_com_um_unico_elemento():
    assert Strongest_Extension("Cls", ["Only"]) == "Cls.Only"


def test_r1_primeiro_elemento_e_o_mais_forte():
    assert Strongest_Extension("C", ["ABCD", "a", "b"]) == "C.ABCD"


# ---------------------------------------------------------------------------
# R1 - Caracteres não alfabéticos são ignorados na contagem
# ---------------------------------------------------------------------------

def test_r1_digitos_e_simbolos_nao_contam_para_forca():
    # 'A1B2' -> CAP=2, SM=0 -> 2 ; 'AB' -> 2 ; empate -> primeira
    assert Strongest_Extension("C", ["A1B2", "AB"]) == "C.A1B2"


def test_r1_digitos_nao_contam_como_minuscula_ou_maiuscula():
    # '123' -> força 0 ; 'a' -> força -1 ; '123' é mais forte
    assert Strongest_Extension("C", ["a", "123"]) == "C.123"


def test_r1_underscore_e_ignorado():
    # '_A_' -> força 1 ; 'b' -> força -1
    assert Strongest_Extension("C", ["b", "_A_"]) == "C._A_"


def test_r1_espacos_sao_ignorados():
    # 'A B' -> força 2 ; 'AB' -> força 2 ; empate -> primeira
    assert Strongest_Extension("C", ["A B", "AB"]) == "C.A B"


# ---------------------------------------------------------------------------
# R1 - Caracteres acentuados/Unicode: isalpha/isupper/islower
# ---------------------------------------------------------------------------

def test_r1_letras_acentuadas_maiusculas_contam_como_cap():
    # 'ÇÃ' -> CAP=2 ; 'AB' -> CAP=2 ; empate -> primeira
    assert Strongest_Extension("C", ["AB", "ÇÃ"]) == "C.AB"
    assert Strongest_Extension("C", ["ÇÃ", "ab"]) == "C.ÇÃ"


def test_r1_letras_acentuadas_minusculas_contam_como_sm():
    # 'ção' -> SM=3 -> força -3 ; 'ab' -> força -2 (mais forte)
    assert Strongest_Extension("C", ["ção", "ab"]) == "C.ab"


# ---------------------------------------------------------------------------
# R1 - Nome da classe: concatenação com ponto
# ---------------------------------------------------------------------------

def test_r1_formato_concatenacao_com_ponto():
    assert Strongest_Extension("Foo", ["BAR"]) == "Foo.BAR"


def test_r1_nome_de_classe_vazio():
    assert Strongest_Extension("", ["AB"]) == ".AB"


def test_r1_extensao_vazia_retorna_classe_com_ponto_final():
    assert Strongest_Extension("Cls", [""]) == "Cls."


def test_r1_extensao_vazia_nao_vence_extensao_valida_fraca():
    # '' força 0 ; 'ab' força -2 -> '' é mais forte
    assert Strongest_Extension("Cls", ["ab", ""]) == "Cls."


def test_r1_extensao_vazia_como_primeira_com_empate():
    # '' força 0 ; 'A' força 1 -> 'A' vence
    assert Strongest_Extension("Cls", ["", "A"]) == "Cls.A"


def test_r1_nome_de_classe_com_espacos_e_caracteres_especiais():
    assert Strongest_Extension("My Class!", ["XY"]) == "My Class!.XY"


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / limites do código
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_levanta_index_error():
    # extensions[0] é acessado diretamente; lista vazia gera IndexError
    with pytest.raises(IndexError):
        Strongest_Extension("C", [])


def test_r1_none_como_lista_levanta_type_error():
    with pytest.raises(TypeError):
        Strongest_Extension("C", None)


def test_r1_extensao_nao_string_levanta_attribute_error():
    # int não possui iteração de caracteres; comportamento atual: TypeError
    with pytest.raises(TypeError):
        Strongest_Extension("C", [123])


def test_r1_class_name_none_levanta_type_error():
    # concatenação de None com str falha
    with pytest.raises(TypeError):
        Strongest_Extension(None, ["AB"])


# ---------------------------------------------------------------------------
# R1 - Múltiplas extensões com ordem de força variada
# ---------------------------------------------------------------------------

def test_r1_ordem_decrescente_de_forca():
    assert Strongest_Extension("C", ["AAA", "AA", "A"]) == "C.AAA"


def test_r1_ordem_crescente_de_forca():
    assert Strongest_Extension("C", ["A", "AA", "AAA"]) == "C.AAA"


def test_r1_lista_com_muitas_extensoes_fracas_e_uma_forte():
    lista = ["a"] * 50 + ["ZZ"] + ["b"] * 50
    assert Strongest_Extension("C", lista) == "C.ZZ"


def test_r1_lista_com_muitas_extensoes_iguais_retorna_primeira():
    lista = ["AB"] * 20
    assert Strongest_Extension("C", lista) == "C.AB"
