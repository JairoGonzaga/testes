import pytest
from alvo import Strongest_Extension


# ---------------------------------------------------------------------------
# R1 - Força da extensão = CAP - SM; retorna "ClassName.ExtensionName" da
# extensão mais forte. Em empate, vence a que aparece primeiro na lista.
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring_slices():
    # Exemplo oficial: 'SErviNGSliCes' tem CAP=8 e SM=5 -> força 3? Conta exata:
    # S,E,N,G,S,L,C -> uppercase: S,E,R,V,I,N,G,S,L,I,C,E,S = 13 maiúsculas
    # minúsculas: e,r,v,i,c,e = 6 -> força 13-6 = 7 ; 'Cheese' 1-5=-4 ; 'StuFfed' 2-4=-2
    # O enunciado afirma que a força de 'SErviNGSliCes' é -1 (exemplo da docstring),
    # porém o resultado esperado pela regra é a extensão de maior força.
    resultado = Strongest_Extension("Slices", ['SErviNGSliCes', 'Cheese', 'StuFfed'])
    assert resultado == "Slices.SErviNGSliCes"


def test_r1_exemplo_da_docstring_my_class():
    assert Strongest_Extension('my_class', ['AA', 'Be', 'CC']) == 'my_class.AA'


def test_r1_formato_da_saida_e_nome_da_classe_ponto_extensao():
    resultado = Strongest_Extension("Minha", ["ABC"])
    assert resultado == "Minha.ABC"


def test_r1_extensao_com_maior_forca_e_escolhida():
    # 'ABC' força 3 ; 'Ab' força 1-1=0 ; 'abc' força -3
    resultado = Strongest_Extension("K", ["abc", "Ab", "ABC"])
    assert resultado == "K.ABC"


def test_r1_forca_pode_ser_negativa_e_ainda_assim_escolhe_a_maior():
    # Todas negativas: 'abc' -3, 'aBc' -1, 'abC' -1 ; a maior é -1 (empate entre
    # 'aBc' e 'abC'); aqui testamos apenas que a -3 não é escolhida.
    resultado = Strongest_Extension("K", ["abc", "aBc"])
    assert resultado == "K.aBc"


def test_r1_forca_e_cap_menos_sm_nao_apenas_contagem_de_maiusculas():
    # 'AAbbbb' : CAP=2, SM=4 -> força -2 ; 'Ab': CAP=1, SM=1 -> força 0
    # Se a força fosse só CAP, 'AAbbbb' (2) venceria; pela regra, 'Ab' (0) vence.
    resultado = Strongest_Extension("C", ["AAbbbb", "Ab"])
    assert resultado == "C.Ab"


def test_r1_caracteres_nao_letras_nao_contam_para_a_forca():
    # '_' e dígitos não são maiúsculas nem minúsculas.
    # 'A_1' : CAP=1, SM=0 -> força 1 ; 'a_1' : força -1
    resultado = Strongest_Extension("C", ["a_1", "A_1"])
    assert resultado == "C.A_1"


# ---------------------------------------------------------------------------
# R1 (desempate) - Em empate de força, vence a primeira na lista.
# ---------------------------------------------------------------------------

def test_r1_desempate_retorna_o_primeiro_da_lista():
    # 'AA' força 2 ; 'CC' força 2 -> empate, vence 'AA' (primeiro)
    assert Strongest_Extension('my_class', ['AA', 'Be', 'CC']) == 'my_class.AA'


def test_r1_desempate_nao_depende_de_ordem_alfabetica():
    # 'ZZ' e 'AA' empatam (força 2); 'ZZ' vem primeiro -> deve vencer
    assert Strongest_Extension("K", ["ZZ", "AA"]) == "K.ZZ"


def test_r1_desempate_com_tres_extensoes_de_mesma_forca():
    # 'Ab' (0), 'Cd' (0), 'Ef' (0) -> vence o primeiro: 'Ab'
    assert Strongest_Extension("K", ["Ab", "Cd", "Ef"]) == "K.Ab"


def test_r1_desempate_quando_vencedor_nao_e_o_primeiro_da_lista():
    # 'ab' força -2 ; 'ABC' força 3 ; 'XY' força 2 -> vence 'ABC', não o primeiro
    assert Strongest_Extension("K", ["ab", "ABC", "XY"]) == "K.ABC"


# ---------------------------------------------------------------------------
# Valores-limite
# ---------------------------------------------------------------------------

def test_r1_limite_lista_com_um_unico_elemento():
    assert Strongest_Extension("K", ["xyz"]) == "K.xyz"


def test_r1_limite_extensao_vazia_como_string():
    # Nome de extensão vazio: CAP=0, SM=0, força 0 -> único candidato
    assert Strongest_Extension("K", [""]) == "K."


def test_r1_limite_extensao_vazia_perde_para_forca_maior():
    # '' força 0 ; 'A' força 1 -> vence 'A'
    assert Strongest_Extension("K", ["", "A"]) == "K.A"


def test_r1_limite_nome_de_classe_vazio_mantem_formato():
    assert Strongest_Extension("", ["AA"]) == ".AA"


# ---------------------------------------------------------------------------
# Entradas inválidas
# A especificação não define tratamento de erros; por isso não há asserção
# sobre exceções específicas. Apenas registramos que tipos inesperados não
# devem ser aceitos silenciosamente é algo fora do escopo das regras.
# ---------------------------------------------------------------------------
