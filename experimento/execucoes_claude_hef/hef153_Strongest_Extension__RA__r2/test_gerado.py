import pytest
from alvo import Strongest_Extension


# ---------------------------------------------------------------------------
# R1 - Seleção da extensão mais forte (CAP - SM), com desempate pela ordem
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring_slices():
    # Exemplo da especificação: 'SErviNGSliCes' tem força -1 e é a mais forte
    result = Strongest_Extension("Slices", ["SErviNGSliCes", "Cheese", "StuFfed"])
    assert result == "Slices.SErviNGSliCes"


def test_r1_exemplo_da_docstring_my_class():
    result = Strongest_Extension("my_class", ["AA", "Be", "CC"])
    assert result == "my_class.AA"


def test_r1_formato_class_name_ponto_extensao():
    result = Strongest_Extension("Foo", ["ABC"])
    assert result == "Foo.ABC"
    assert result.count(".") == 1
    assert result.split(".") == ["Foo", "ABC"]


def test_r1_seleciona_maior_forca_entre_varias():
    # Forças: 'Aa' = 0, 'AAA' = 3, 'aaa' = -3, 'AAa' = 1
    result = Strongest_Extension("C", ["Aa", "AAA", "aaa", "AAa"])
    assert result == "C.AAA"


def test_r1_seleciona_extensao_do_meio():
    # Forças: 'aa' = -2, 'AAAA' = 4, 'Aa' = 0
    result = Strongest_Extension("C", ["aa", "AAAA", "Aa"])
    assert result == "C.AAAA"


def test_r1_seleciona_extensao_do_final_quando_mais_forte():
    # Forças: 'a' = -1, 'b' = -1, 'AB' = 2
    result = Strongest_Extension("C", ["a", "b", "AB"])
    assert result == "C.AB"


def test_r1_extensao_mais_forte_negativa():
    # Todas negativas: 'aaa' = -3, 'aa' = -2, 'a' = -1 -> 'a'
    result = Strongest_Extension("C", ["aaa", "aa", "a"])
    assert result == "C.a"


# ---------------------------------------------------------------------------
# R2 - Desempate: em empate de força, vence a primeira da lista
# ---------------------------------------------------------------------------

def test_r2_empate_retorna_primeira_da_lista():
    # 'AA' e 'CC' têm força 2; deve vencer 'AA'
    result = Strongest_Extension("my_class", ["AA", "Be", "CC"])
    assert result == "my_class.AA"


def test_r2_empate_entre_duas_extensoes_iguais_forca_diferente_texto():
    # 'AB' e 'CD' têm força 2; deve vencer 'AB' (primeira)
    result = Strongest_Extension("C", ["AB", "CD"])
    assert result == "C.AB"


def test_r2_empate_no_maximo_com_extensao_posterior_mais_fraca():
    # 'AAA' = 3 é o máximo, 'BBB' = 3 empata; vence 'AAA'
    result = Strongest_Extension("C", ["x", "AAA", "BBB"])
    assert result == "C.AAA"


def test_r2_empate_todas_com_mesma_forca_retorna_primeira():
    result = Strongest_Extension("C", ["Ab", "Cd", "Ef"])
    assert result == "C.Ab"


def test_r2_empate_todas_iguais_string_identica():
    result = Strongest_Extension("C", ["Z", "Z", "Z"])
    assert result == "C.Z"


def test_r2_empate_maximo_no_inicio_e_no_fim():
    # 'AA' = 2 e 'BB' = 2 (inicio e fim), 'a' = -1 no meio
    result = Strongest_Extension("C", ["AA", "a", "BB"])
    assert result == "C.AA"


def test_r2_empate_maximo_so_no_fim_nao_empata_com_primeira_menor():
    # 'a' = -1, 'AA' = 2 -> vence 'AA', nao ha empate
    result = Strongest_Extension("C", ["a", "AA"])
    assert result == "C.AA"


# ---------------------------------------------------------------------------
# R3 - Contagem considera apenas caracteres alfabeticos (isalpha)
# ---------------------------------------------------------------------------

def test_r3_digitos_nao_contam_para_forca():
    # 'A1' = 1 (so 'A' conta), 'AA' = 2 -> 'AA' vence
    result = Strongest_Extension("C", ["A1", "AA"])
    assert result == "C.AA"


def test_r3_digitos_nao_contam_como_minusculas():
    # '11' = 0, 'Ab' = 0 -> empate, vence primeira '11'
    result = Strongest_Extension("C", ["11", "Ab"])
    assert result == "C.11"


def test_r3_caracteres_especiais_nao_contam():
    # '_A_' = 1 ('A'), 'AA' = 2 -> 'AA' vence
    result = Strongest_Extension("C", ["_A_", "AA"])
    assert result == "C.AA"


def test_r3_underscore_e_espaco_nao_contam():
    # 'A B' = 2 (letras 'A','B'), 'A_' = 1 -> 'A B'
    result = Strongest_Extension("C", ["A_", "A B"])
    assert result == "C.A B"


def test_r3_extensao_so_com_digitos_tem_forca_zero():
    # '123' = 0, 'a' = -1 -> '123' vence
    result = Strongest_Extension("C", ["a", "123"])
    assert result == "C.123"


def test_r3_extensao_so_com_caracteres_nao_alfabeticos_forca_zero():
    # '!!!' = 0, 'aa' = -2 -> '!!!' vence
    result = Strongest_Extension("C", ["aa", "!!!"])
    assert result == "C.!!!"


def test_r3_letras_acentuadas_sao_alfabeticas():
    # 'É' é maiúscula (isupper) e alfabética: 'ÉÉ' = 2 > 'ab' = -2
    result = Strongest_Extension("C", ["ab", "ÉÉ"])
    assert result == "C.ÉÉ"


# ---------------------------------------------------------------------------
# R4 - Forca = (quantidade de maiusculas) - (quantidade de minusculas)
# ---------------------------------------------------------------------------

def test_r4_forca_so_maiusculas_positiva():
    result = Strongest_Extension("C", ["a", "ABC"])
    assert result == "C.ABC"


def test_r4_forca_so_minusculas_negativa():
    result = Strongest_Extension("C", ["abc", "ab"])
    assert result == "C.ab"


def test_r4_forca_zero_com_igual_quantidade():
    # 'Aa' = 0, 'a' = -1 -> 'Aa'
    result = Strongest_Extension("C", ["a", "Aa"])
    assert result == "C.Aa"


def test_r4_forca_exemplo_documentado_menos_um():
    # 'SErviNGSliCes': 6 maiusculas (S,E,N,G,S,C) e 6 minusculas (e,r,v,i,l,i,e... )
    # validado pelo proprio exemplo: forca -1
    result = Strongest_Extension("C", ["SErviNGSliCes", "aaa"])
    assert result == "C.SErviNGSliCes"


def test_r4_forca_maxima_uma_extensao_muitas_maiusculas():
    result = Strongest_Extension("C", ["ABCDEFGH", "ABCD"])
    assert result == "C.ABCDEFGH"


def test_r4_forca_minima_uma_extensao_muitas_minusculas():
    result = Strongest_Extension("C", ["abcdefgh", "abcd"])
    assert result == "C.abcd"


# ---------------------------------------------------------------------------
# R5 - Valores-limite e casos de borda
# ---------------------------------------------------------------------------

def test_r5_lista_com_um_unico_elemento():
    result = Strongest_Extension("C", ["x"])
    assert result == "C.x"


def test_r5_limite_forca_igual_a_primeira_nao_substitui():
    # my_val inicial = 1 ('A'); 'B' tambem 1 -> nao substitui (estritamente maior)
    result = Strongest_Extension("C", ["A", "B"])
    assert result == "C.A"


def test_r5_limite_forca_uma_unidade_maior_substitui():
    # 'a' = -1; 'AA' = 2 -> maior, substitui
    result = Strongest_Extension("C", ["a", "AA"])
    assert result == "C.AA"


def test_r5_limite_forca_uma_unidade_menor_nao_substitui():
    # 'AA' = 2; 'A' = 1 -> nao substitui
    result = Strongest_Extension("C", ["AA", "A"])
    assert result == "C.AA"


def test_r5_string_vazia_como_extensao():
    # '' tem forca 0; 'a' tem -1 -> '' vence
    result = Strongest_Extension("C", ["a", ""])
    assert result == "C."


def test_r5_string_vazia_como_primeira_extensao():
    # '' = 0 (inicial); 'a' = -1 nao substitui
    result = Strongest_Extension("C", ["", "a"])
    assert result == "C."


def test_r5_class_name_vazio():
    result = Strongest_Extension("", ["AA"])
    assert result == ".AA"


def test_r5_class_name_com_espacos_preservado():
    result = Strongest_Extension("my class", ["AA"])
    assert result == "my class.AA"


def test_r5_class_name_com_ponto_preservado():
    result = Strongest_Extension("a.b", ["AA"])
    assert result == "a.b.AA"


def test_r5_extensoes_com_maiusculas_e_minusculas_mistas():
    # 'aBcD' = 2-2 = 0; 'XyZ' = 2-1 = 1 -> 'XyZ'
    result = Strongest_Extension("C", ["aBcD", "XyZ"])
    assert result == "C.XyZ"


# ---------------------------------------------------------------------------
# R6 - Entradas invalidas
# ---------------------------------------------------------------------------

def test_r6_lista_vazia_levanta_index_error():
    # O codigo acessa extensions[0] sem validacao
    with pytest.raises(IndexError):
        Strongest_Extension("C", [])


def test_r6_extensions_none_levanta_type_error():
    with pytest.raises(TypeError):
        Strongest_Extension("C", None)


def test_r6_class_name_none_levanta_type_error():
    # None + "." lanca TypeError
    with pytest.raises(TypeError):
        Strongest_Extension(None, ["AA"])


def test_r6_extensao_nao_string_levanta_attribute_error():
    # int nao possui iteracao de caracteres
    with pytest.raises(TypeError):
        Strongest_Extension("C", [123])


def test_r6_class_name_nao_string_levanta_type_error():
    with pytest.raises(TypeError):
        Strongest_Extension(42, ["AA"])
