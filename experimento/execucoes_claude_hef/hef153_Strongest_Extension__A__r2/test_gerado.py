import pytest
from alvo import Strongest_Extension


# ---------------------------------------------------------------------------
# R1 — Força da extensão = CAP - SM; retorna "ClassName.ExtensionName" da
# extensão mais forte; em empate, a primeira da lista.
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring_slices():
    # Exemplo da especificação: 'SErviNGSliCes' tem força -1, a maior.
    resultado = Strongest_Extension(
        "Slices", ["SErviNGSliCes", "Cheese", "StuFfed"]
    )
    assert resultado == "Slices.SErviNGSliCes"


def test_r1_exemplo_da_docstring_my_class():
    # Exemplo explícito da especificação.
    assert Strongest_Extension("my_class", ["AA", "Be", "CC"]) == "my_class.AA"


def test_r1_formato_retorno_nome_classe_ponto_extensao():
    resultado = Strongest_Extension("Minha", ["ABC"])
    assert resultado == "Minha.ABC"


def test_r1_escolhe_extensao_com_maior_forca_cap_menos_sm():
    # 'AAAA' força 4; 'Abc' força 1-2=-1; 'aaaa' força -4.
    resultado = Strongest_Extension("K", ["Abc", "AAAA", "aaaa"])
    assert resultado == "K.AAAA"


def test_r1_forca_calculada_como_cap_menos_sm_e_nao_outra_medida():
    # 'ABcd' -> CAP=2, SM=2, força 0.
    # 'ABCd' -> CAP=3, SM=1, força 2  (vencedora).
    # Se a força fosse apenas CAP, 'ABCD' (4) venceria; aqui não há 'ABCD'.
    resultado = Strongest_Extension("K", ["ABcd", "ABCd"])
    assert resultado == "K.ABCd"


def test_r1_extensao_apenas_maiusculas_vence_apenas_minusculas():
    # 'XYZ' força 3; 'xyz' força -3.
    assert Strongest_Extension("C", ["xyz", "XYZ"]) == "C.XYZ"


def test_r1_extensao_com_mais_minusculas_perde_para_menos_minusculas():
    # 'Ab' força 0; 'abcd' força -4.
    assert Strongest_Extension("C", ["abcd", "Ab"]) == "C.Ab"


def test_r1_desempate_retorna_primeira_da_lista_no_empate():
    # 'AA' força 2 e 'BB' força 2: empate, vence o primeiro.
    assert Strongest_Extension("my_class", ["AA", "BB"]) == "my_class.AA"


def test_r1_desempate_com_tres_empatadas_retorna_a_primeira():
    # 'Aa' (0), 'Bb' (0), 'Cc' (0): todas empatadas.
    assert Strongest_Extension("C", ["Aa", "Bb", "Cc"]) == "C.Aa"


def test_r1_desempate_nao_depende_de_ordem_alfabetica():
    # 'Zz' e 'Aa' empatam em força 0; a primeira na lista é 'Zz'.
    assert Strongest_Extension("C", ["Zz", "Aa"]) == "C.Zz"


def test_r1_desempate_quando_vencedora_nao_e_primeira_mas_empata_com_outra():
    # 'Ab' (0) primeira; 'AAb' (1) é a maior; 'Cd' (0) empata com 'Ab' mas não vence.
    assert Strongest_Extension("C", ["Ab", "AAb", "Cd"]) == "C.AAb"


# ---------------------------------------------------------------------------
# Valores-limite de R1 (fronteiras da força)
# ---------------------------------------------------------------------------

def test_r1_limite_extensao_com_um_caractere_maiusculo():
    # 'A' força 1.
    assert Strongest_Extension("C", ["a", "A"]) == "C.A"


def test_r1_limite_extensao_com_um_caractere_minusculo():
    # 'a' força -1.
    assert Strongest_Extension("C", ["a", "b"]) == "C.a"


def test_r1_limite_forca_zero_com_mesma_quantidade_de_maiusculas_e_minusculas():
    # 'Aa' força 0; 'a' força -1 -> vence 'Aa'.
    assert Strongest_Extension("C", ["a", "Aa"]) == "C.Aa"


def test_r1_limite_forca_negativa_ainda_e_escolhida_se_for_a_maior():
    # Todas negativas: 'ab' (-2), 'a' (-1). Maior é 'a'.
    assert Strongest_Extension("C", ["ab", "a"]) == "C.a"


def test_r1_limite_forca_negativa_e_empate_retorna_primeira():
    # 'ab' (-2) e 'cd' (-2): empate, vence a primeira.
    assert Strongest_Extension("C", ["ab", "cd"]) == "C.ab"


# ---------------------------------------------------------------------------
# Entradas de lista unitária / conteúdo especial (dentro das regras)
# ---------------------------------------------------------------------------

def test_r1_lista_com_uma_unica_extensao_retorna_essa_extensao():
    assert Strongest_Extension("Classe", ["qualquer"]) == "Classe.qualquer"


def test_r1_caracteres_nao_letras_nao_contam_para_forca():
    # '1_2' não tem letras: força 0. 'A' força 1 -> vence 'A'.
    assert Strongest_Extension("C", ["1_2", "A"]) == "C.A"


def test_r1_extensao_com_digitos_e_maiusculas_conta_apenas_letras():
    # 'A1B2' CAP=2, SM=0 -> força 2. 'AB' também força 2 -> empate, vence 'A1B2'.
    assert Strongest_Extension("C", ["A1B2", "AB"]) == "C.A1B2"


def test_r1_nome_de_classe_e_preservado_no_retorno():
    # O nome da classe é repetido literalmente antes do ponto.
    assert Strongest_Extension("Minha_Classe2", ["XY"]) == "Minha_Classe2.XY"
