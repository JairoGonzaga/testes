import pytest
from alvo import Strongest_Extension


# ---------------------------------------------------------------------------
# R1 - Escolha da extensão mais forte: strength = CAP - SM
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring_slices():
    # Exemplo oficial: 'SErviNGSliCes' tem força -1 e é a mais forte
    result = Strongest_Extension("Slices", ["SErviNGSliCes", "Cheese", "StuFfed"])
    assert result == "Slices.SErviNGSliCes"


def test_r1_exemplo_da_docstring_my_class():
    result = Strongest_Extension("my_class", ["AA", "Be", "CC"])
    assert result == "my_class.AA"


def test_r1_formato_de_retorno_nome_da_classe_ponto_extensao():
    result = Strongest_Extension("Foo", ["Bar"])
    assert result == "Foo.Bar"
    assert result.count(".") == 1


def test_r1_escolhe_extensao_com_maior_forca_no_meio_da_lista():
    # Forças: 'ab'=-2, 'ABC'=3, 'Ab'=0 -> vence 'ABC'
    result = Strongest_Extension("C", ["ab", "ABC", "Ab"])
    assert result == "C.ABC"


def test_r1_escolhe_extensao_com_maior_forca_no_fim_da_lista():
    # Forças: 'aa'=-2, 'bb'=-2, 'AAA'=3 -> vence 'AAA' (última)
    result = Strongest_Extension("C", ["aa", "bb", "AAA"])
    assert result == "C.AAA"


def test_r1_forca_so_maiusculas_positiva():
    # 'XYZ' tem força 3
    result = Strongest_Extension("K", ["xyz", "XYZ"])
    assert result == "K.XYZ"


def test_r1_forca_so_minusculas_negativa():
    # 'abc' tem força -3; sozinha ainda é escolhida
    result = Strongest_Extension("K", ["abc"])
    assert result == "K.abc"


def test_r1_forca_zero_com_igual_numero_de_maiusculas_e_minusculas():
    # 'AbCd' -> CAP=2, SM=2 -> força 0
    result = Strongest_Extension("K", ["ab", "AbCd"])
    assert result == "K.AbCd"


def test_r1_forca_negativa_sem_maiusculas_ganha_de_pior_negativa():
    # 'aaaa'=-4, 'aa'=-2 -> vence 'aa'
    result = Strongest_Extension("K", ["aaaa", "aa"])
    assert result == "K.aa"


# ---------------------------------------------------------------------------
# R2 - Empate: prevalece a primeira extensão da lista
# ---------------------------------------------------------------------------

def test_r2_empate_retorna_primeira_da_lista():
    # Ambas com força 0
    result = Strongest_Extension("K", ["Ab", "aB"])
    assert result == "K.Ab"


def test_r2_empate_entre_tres_retorna_a_primeira():
    # Todas com força 1
    result = Strongest_Extension("K", ["A", "B", "C"])
    assert result == "K.A"


def test_r2_empate_com_primeira_nao_sendo_a_ultima():
    # 'AA'=2 e 'BB'=2 empatam; a primeira ('AA') deve vencer
    result = Strongest_Extension("K", ["AA", "BB", "c"])
    assert result == "K.AA"


def test_r2_empate_no_pior_caso_mantem_primeira():
    # 'aa'=-2 e 'bb'=-2; deve manter 'aa'
    result = Strongest_Extension("K", ["aa", "bb"])
    assert result == "K.aa"


def test_r2_empate_com_maior_forca_depois_do_empate_inicial():
    # 'Ab'=0 e 'Cd'=0 empatam (primeira vence); 'EFG'=3 vence depois
    result = Strongest_Extension("K", ["Ab", "Cd", "EFG"])
    assert result == "K.EFG"


# ---------------------------------------------------------------------------
# R1/R2 - Limites da comparação estrita (val > my_val)
# ---------------------------------------------------------------------------

def test_r1_limite_diferenca_de_um_substitui_a_atual():
    # 'a'=-1, 'A'=1 -> diferença 2 ; 'Ab'=0 vs 'a'=-1 -> diferença 1
    result = Strongest_Extension("K", ["a", "Ab"])
    assert result == "K.Ab"


def test_r2_limite_diferenca_zero_nao_substitui():
    # 'Ab' e 'aB' têm força 0: não deve substituir
    result = Strongest_Extension("K", ["Ab", "aB"])
    assert result == "K.Ab"


def test_r1_limite_menos_um_de_diferenca_substitui_se_maior():
    # 'aa'=-2 vs 'a'=-1 -> 'a' é mais forte (diferença de 1)
    result = Strongest_Extension("K", ["aa", "a"])
    assert result == "K.a"


# ---------------------------------------------------------------------------
# R1 - Só letras contam (isalpha)
# ---------------------------------------------------------------------------

def test_r1_digitos_nao_contam_para_forca():
    # 'A1' -> CAP=1, SM=0 -> força 1 ; 'AA' -> força 2 vence
    result = Strongest_Extension("K", ["A1", "AA"])
    assert result == "K.AA"


def test_r1_digitos_nao_penalizam_nem_bonificam():
    # '123' -> força 0 ; 'a' -> força -1 ; '123' vence
    result = Strongest_Extension("K", ["a", "123"])
    assert result == "K.123"


def test_r1_underscore_nao_conta():
    # 'A_' -> força 1 ; 'AB' -> força 2 vence
    result = Strongest_Extension("K", ["A_", "AB"])
    assert result == "K.AB"


def test_r1_caracteres_especiais_nao_contam():
    # '@#!' -> força 0 ; 'a' -> força -1 ; '@#!' vence
    result = Strongest_Extension("K", ["a", "@#!"])
    assert result == "K.@#!"


def test_r1_espaco_nao_conta_como_letra():
    # 'A B' -> CAP=2 (ignora espaço) -> força 2 ; 'AA' -> força 2 empata: vence 'A B' se primeiro
    result = Strongest_Extension("K", ["A B", "AA"])
    assert result == "K.A B"


def test_r1_nome_so_com_digitos_tem_forca_zero():
    # '42' força 0 ; 'a' força -1 ; '42' vence
    result = Strongest_Extension("K", ["a", "42"])
    assert result == "K.42"


# ---------------------------------------------------------------------------
# R1 - Caracteres acentuados/unicode (isupper / islower)
# ---------------------------------------------------------------------------

def test_r1_letras_acentuadas_maiusculas_contam_como_cap():
    # 'ÁÉ' -> CAP=2 -> força 2 ; 'AA' -> força 2 empata: vence a primeira
    result = Strongest_Extension("K", ["ÁÉ", "AA"])
    assert result == "K.ÁÉ"


def test_r1_letras_acentuadas_minusculas_contam_como_sm():
    # 'áé' -> SM=2 -> força -2 ; 'a' -> força -1 vence
    result = Strongest_Extension("K", ["áé", "a"])
    assert result == "K.a"


# ---------------------------------------------------------------------------
# Entradas de tamanho mínimo / casos de borda
# ---------------------------------------------------------------------------

def test_r1_lista_com_um_unico_elemento_retorna_esse_elemento():
    result = Strongest_Extension("Classe", ["xYz"])
    assert result == "Classe.xYz"


def test_r1_string_vazia_como_extensao_retorna_classe_ponto_vazio():
    # Única extensão vazia: força 0, retorna 'K.'
    result = Strongest_Extension("K", [""])
    assert result == "K."


def test_r2_string_vazia_empata_e_primeira_e_mantida():
    # '' força 0 ; 'AB' força 2 vence (não é empate)
    result = Strongest_Extension("K", ["", "AB"])
    assert result == "K.AB"


def test_r2_string_vazia_no_inicio_com_extensao_de_forca_zero_depois():
    # '' força 0 e 'Ab' força 0 empatam -> mantém ''
    result = Strongest_Extension("K", ["", "Ab"])
    assert result == "K."


def test_r1_nome_de_classe_vazio_ainda_forma_string():
    result = Strongest_Extension("", ["AB"])
    assert result == ".AB"


def test_r1_nome_de_classe_com_espacos_preservado():
    result = Strongest_Extension("minha classe", ["AB"])
    assert result == "minha classe.AB"


# ---------------------------------------------------------------------------
# Entradas inválidas
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_levanta_indexerror():
    # O código acessa extensions[0] diretamente
    with pytest.raises(IndexError):
        Strongest_Extension("K", [])


def test_r1_extensions_none_levanta_typeerror():
    with pytest.raises(TypeError):
        Strongest_Extension("K", None)


def test_r1_extensao_nao_string_levanta_attributeerror():
    # inteiro não possui iteração de caracteres nem .isalpha()
    with pytest.raises((TypeError, AttributeError)):
        Strongest_Extension("K", [123])


def test_r1_class_name_nao_string_com_concatenacao_levanta_typeerror():
    # class_name + "." falha se for inteiro
    with pytest.raises(TypeError):
        Strongest_Extension(123, ["AB"])
