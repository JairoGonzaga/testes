import pytest
from alvo import Strongest_Extension


# ---------------------------------------------------------------------------
# R1 - Caso de exemplo da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring_slices():
    # 'SErviNGSliCes': CAP=8 (S,E,N,G,S,C,S,... ) -> valor calculado pelo código
    result = Strongest_Extension("Slices", ["SErviNGSliCes", "Cheese", "StuFfed"])
    assert result == "Slices.SErviNGSliCes"


def test_r1_exemplo_da_docstring_my_class():
    result = Strongest_Extension("my_class", ["AA", "Be", "CC"])
    assert result == "my_class.AA"


# ---------------------------------------------------------------------------
# R1 - Cálculo da força: CAP - SM (apenas letras contam)
# ---------------------------------------------------------------------------

def test_r1_forca_maior_com_mais_maiusculas():
    # 'AAA' tem força 3; 'aaa' tem força -3
    result = Strongest_Extension("C", ["aaa", "AAA"])
    assert result == "C.AAA"


def test_r1_forca_menor_com_mais_minusculas():
    # 'Ab' força 0; 'abc' força -3 -> 'Ab' é o mais forte
    result = Strongest_Extension("C", ["abc", "Ab"])
    assert result == "C.Ab"


def test_r1_forca_fracao_cap_menos_sm():
    # 'ABc': CAP=2, SM=1 -> 1 ; 'ABCd': CAP=3, SM=1 -> 2 ; vence 'ABCd'
    result = Strongest_Extension("K", ["ABc", "ABCd"])
    assert result == "K.ABCd"


def test_r1_forca_negativa_resultado_correto():
    # 'abcD' força -2 ; 'abcdE' força -3 -> 'abcD' vence
    result = Strongest_Extension("K", ["abcdE", "abcD"])
    assert result == "K.abcD"


def test_r1_ignora_digitos_e_simbolos_no_calculo():
    # '1234ABC' : CAP=3, SM=0 -> 3 ; 'ab' : -2 -> vence '1234ABC'
    result = Strongest_Extension("K", ["ab", "1234ABC"])
    assert result == "K.1234ABC"


def test_r1_digitos_nao_penalizam_forca():
    # 'A1' : CAP=1, SM=0 -> 1 ; 'Ab' : 1-1=0 -> vence 'A1'
    result = Strongest_Extension("K", ["Ab", "A1"])
    assert result == "K.A1"


def test_r1_simbolos_nao_contam():
    # 'A!!!' força 1 ; 'a' força -1 -> 'A!!!'
    result = Strongest_Extension("K", ["a", "A!!!"])
    assert result == "K.A!!!"


def test_r1_apenas_simbolos_tem_forca_zero():
    # '!!!' força 0 ; 'a' força -1 -> '!!!' vence
    result = Strongest_Extension("K", ["a", "!!!"])
    assert result == "K.!!!"


def test_r1_espacos_nao_contam():
    # 'A B' força 1 (apenas 'A' conta); 'ab' força -2 -> 'A B'
    result = Strongest_Extension("K", ["ab", "A B"])
    assert result == "K.A B"


# ---------------------------------------------------------------------------
# R1 - Empate: vence o primeiro da lista (comparação estrita '>')
# ---------------------------------------------------------------------------

def test_r1_empate_vence_o_primeiro():
    # 'AB' e 'CD' têm força 2 -> 'AB' vem primeiro
    result = Strongest_Extension("K", ["AB", "CD"])
    assert result == "K.AB"


def test_r1_empate_vence_o_primeiro_ordem_invertida():
    result = Strongest_Extension("K", ["CD", "AB"])
    assert result == "K.CD"


def test_r1_empate_entre_tres_retorna_primeiro():
    result = Strongest_Extension("K", ["xA", "Ax", "yB"])
    assert result == "K.xA"


def test_r1_empate_com_primeiro_forte_e_depois_repetido():
    result = Strongest_Extension("K", ["AA", "AA"])
    assert result == "K.AA"


def test_r1_empate_nao_substitui_por_igual_posterior():
    # 'Ab' força 0, 'ab'? não; usar 'Aa' (0) seguido de 'Bb' (0)
    result = Strongest_Extension("K", ["Aa", "Bb"])
    assert result == "K.Aa"


# ---------------------------------------------------------------------------
# R1 - Primeiro elemento é o candidato inicial (laço percorre todos)
# ---------------------------------------------------------------------------

def test_r1_primeiro_elemento_unico_retornado():
    result = Strongest_Extension("K", ["xyz"])
    assert result == "K.xyz"


def test_r1_ultimo_elemento_mais_forte_e_selecionado():
    result = Strongest_Extension("K", ["a", "b", "c", "D", "EF"])
    assert result == "K.EF"


def test_r1_elemento_do_meio_mais_forte():
    result = Strongest_Extension("K", ["a", "BB", "c"])
    assert result == "K.BB"


def test_r1_primeiro_eh_o_mais_forte_nao_muda():
    result = Strongest_Extension("K", ["ZZZ", "a", "bb", "C"])
    assert result == "K.ZZZ"


# ---------------------------------------------------------------------------
# R1 - Formato de retorno: ClassName + "." + extensão
# ---------------------------------------------------------------------------

def test_r1_formato_concatenacao_com_ponto():
    result = Strongest_Extension("Foo", ["Bar"])
    assert result == "Foo.Bar"


def test_r1_nome_de_classe_vazio():
    result = Strongest_Extension("", ["AA"])
    assert result == ".AA"


def test_r1_extensao_vazia_retornada_com_ponto():
    # extensão vazia tem força 0 e é a única -> retorna "K."
    result = Strongest_Extension("K", [""])
    assert result == "K."


def test_r1_nome_de_classe_com_espacos_preservado():
    result = Strongest_Extension("My Class", ["AA"])
    assert result == "My Class.AA"


def test_r1_nome_de_classe_com_ponto_preservado():
    result = Strongest_Extension("pkg.mod", ["AA"])
    assert result == "pkg.mod.AA"


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / limites
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_levanta_indexerror():
    # extensions[0] é acessado diretamente -> IndexError
    with pytest.raises(IndexError):
        Strongest_Extension("K", [])


def test_r1_extensao_com_unicode_maiuscula_minuscula():
    # 'É' é maiúscula (força +1); 'ã' minúscula. 'ÉÉ' força 2 ; 'ãã' força -2
    result = Strongest_Extension("K", ["ãã", "ÉÉ"])
    assert result == "K.ÉÉ"


def test_r1_nomes_longos_com_mais_maiusculas():
    big_upper = "A" * 50
    big_lower = "a" * 50
    result = Strongest_Extension("K", [big_lower, big_upper])
    assert result == "K." + big_upper


def test_r1_muitas_extensoes_ultima_vence_por_forca():
    exts = ["a" * i for i in range(1, 20)] + ["Z"]
    result = Strongest_Extension("K", exts)
    assert result == "K.Z"
