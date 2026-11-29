import pytest
from alvo import Strongest_Extension


# ---------------------------------------------------------------------------
# R1 — Força da extensão = (número de maiúsculas) - (número de minúsculas).
#       Retorna "ClassName.StrongestExtensionName" para a extensão mais forte.
#       Em caso de empate, vence a que aparece primeiro na lista.
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring_slices():
    # Exemplo original: 'SErviNGSliCes' tem força -1 e é a mais forte.
    resultado = Strongest_Extension("Slices", ["SErviNGSliCes", "Cheese", "StuFfed"])
    assert resultado == "Slices.SErviNGSliCes"


def test_r1_exemplo_da_docstring_my_class():
    resultado = Strongest_Extension("my_class", ["AA", "Be", "CC"])
    assert resultado == "my_class.AA"


def test_r1_formato_da_saida_nome_da_classe_ponto_extensao():
    resultado = Strongest_Extension("Foo", ["Bar"])
    assert resultado == "Foo.Bar"


def test_r1_extensao_unica_e_retornada_mesmo_com_forca_negativa():
    # Apenas uma extensão: ela é a mais forte por definição.
    resultado = Strongest_Extension("Classe", ["abc"])  # força = 0 - 3 = -3
    assert resultado == "Classe.abc"


def test_r1_escolhe_maior_forca_positiva():
    # 'ABc' -> 2 - 1 = 1 ; 'ab' -> 0 - 2 = -2 ; 'A' -> 1 - 0 = 1
    # Maior força é 1, empatada entre 'ABc' e 'A'; testado em outro caso.
    resultado = Strongest_Extension("X", ["ab", "ABc"])
    assert resultado == "X.ABc"


def test_r1_forca_calculada_corretamente_maiusculas_menos_minusculas():
    # 'ABCd' -> 3 - 1 = 2 ; 'ABCDEFg' -> 6 - 1 = 5 (mais forte)
    resultado = Strongest_Extension("K", ["ABCd", "ABCDEFg", "abcdef"])
    assert resultado == "K.ABCDEFg"


def test_r1_ignora_caracteres_que_nao_sao_letras_na_contagem():
    # Dígitos e underscore não contam como maiúscula nem minúscula.
    # 'A1_2_3' -> 1 - 0 = 1 ; 'a_b_c' -> 0 - 3 = -3
    resultado = Strongest_Extension("Y", ["a_b_c", "A1_2_3"])
    assert resultado == "Y.A1_2_3"


def test_r1_extensao_com_muitas_maiusculas_vence_extensao_com_poucas():
    resultado = Strongest_Extension("Z", ["Xy", "XYZW", "xyz"])
    # 'XYZW' -> 4 ; 'Xy' -> 0 ; 'xyz' -> -3
    assert resultado == "Z.XYZW"


def test_r1_extensao_so_minusculas_tem_forca_negativa_e_perde_para_neutra():
    # 'abc' -> -3 ; 'Abc' -> -1 ; mais forte é 'Abc'
    resultado = Strongest_Extension("W", ["abc", "Abc"])
    assert resultado == "W.Abc"


# ---------------------------------------------------------------------------
# R1 (desempate) — Mesma força: vence a primeira da lista.
# ---------------------------------------------------------------------------

def test_r1_desempate_retorna_primeira_da_lista_entre_empatadas():
    # 'AA' -> 2 ; 'CC' -> 2 ; empate: vence 'AA' (primeira)
    resultado = Strongest_Extension("my_class", ["AA", "Be", "CC"])
    assert resultado == "my_class.AA"


def test_r1_desempate_com_ordem_invertida_retorna_nova_primeira():
    resultado = Strongest_Extension("my_class", ["CC", "Be", "AA"])
    assert resultado == "my_class.CC"


def test_r1_desempate_entre_todas_as_extensoes_iguais():
    resultado = Strongest_Extension("C", ["Ab", "Cd", "Ef"])
    # Todas com força 1 - 1 = 0 ; vence a primeira
    assert resultado == "C.Ab"


def test_r1_desempate_nao_depende_de_ordem_alfabetica():
    # 'Zz' vem antes de 'Aa' na lista; ambas têm força 0.
    resultado = Strongest_Extension("C", ["Zz", "Aa"])
    assert resultado == "C.Zz"


# ---------------------------------------------------------------------------
# Valores-limite
# ---------------------------------------------------------------------------

def test_r1_limite_extensao_com_uma_letra_maiuscula():
    # Força = 1 - 0 = 1
    assert Strongest_Extension("C", ["A"]) == "C.A"


def test_r1_limite_extensao_com_uma_letra_minuscula():
    # Força = 0 - 1 = -1
    assert Strongest_Extension("C", ["a"]) == "C.a"


def test_r1_limite_extensao_sem_letras_forca_zero():
    # Força = 0 - 0 = 0 ; vence sobre a de força negativa
    resultado = Strongest_Extension("C", ["aa", "123"])
    assert resultado == "C.123"


def test_r1_limite_extensao_vazia_como_string():
    # Caso limite: extensão de comprimento zero, força 0.
    resultado = Strongest_Extension("C", ["", "aa"])
    assert resultado == "C."


def test_r1_limite_lista_com_uma_unica_extensao_de_forca_zero():
    assert Strongest_Extension("Base", ["123"]) == "Base.123"


def test_r1_limite_empate_entre_forca_positiva_e_negativa_nao_ocorre_de_forma_invalida():
    # 'AB' -> 2 ; 'ab' -> -2 ; 'AB' vence sem ambiguidade
    assert Strongest_Extension("C", ["ab", "AB"]) == "C.AB"


# ---------------------------------------------------------------------------
# Entradas inválidas (somente quando as regras definem o comportamento)
# As regras não definem o comportamento para lista vazia, então não testamos
# essa situação. Também não há regra sobre tipos inválidos.
# ---------------------------------------------------------------------------

def test_r1_nome_da_classe_e_preservado_na_saida():
    # O nome da classe aparece exatamente como recebido antes do ponto.
    resultado = Strongest_Extension("MyClass_123", ["Ext"])
    assert resultado.startswith("MyClass_123.")
    assert resultado == "MyClass_123.Ext"
