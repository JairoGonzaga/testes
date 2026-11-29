import pytest
from alvo import Strongest_Extension


# ---------------------------------------------------------------------------
# R1 — Caso de exemplo da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_slices():
    # Força (CAP - SM) de 'SErviNGSliCes' = 5 - 6 = -1; é o mais forte
    assert Strongest_Extension("Slices", ["SErviNGSliCes", "Cheese", "StuFfed"]) == "Slices.SErviNGSliCes"


def test_r1_exemplo_docstring_my_class():
    assert Strongest_Extension("my_class", ["AA", "Be", "CC"]) == "my_class.AA"


# ---------------------------------------------------------------------------
# R1 — Cálculo da força: CAP - SM
# ---------------------------------------------------------------------------

def test_r1_forca_apenas_maiusculas_vence_mista():
    # 'AB' tem força 2; 'aB' tem força 1 - 1 = 0
    assert Strongest_Extension("C", ["aB", "AB"]) == "C.AB"


def test_r1_forca_apenas_minusculas_e_negativa():
    # 'ab' tem força -2; 'AB' tem força 2
    assert Strongest_Extension("C", ["ab", "AB"]) == "C.AB"


def test_r1_forca_so_minusculas_perde_para_mista_neutra():
    # 'abc' = -3; 'Ab' = 0
    assert Strongest_Extension("C", ["abc", "Ab"]) == "C.Ab"


def test_r1_forca_sem_letras_e_zero():
    # 'A1' = 1 (uma maiúscula, dígito ignorado); '123' = 0
    assert Strongest_Extension("C", ["123", "A1"]) == "C.A1"


def test_r1_digitos_e_simbolos_nao_contam():
    # 'A_1_2_3' tem força 1; 'AB' tem força 2
    assert Strongest_Extension("C", ["A_1_2_3", "AB"]) == "C.AB"
    # e 'a_1_2_3' tem força -1, perde para 'Z'
    assert Strongest_Extension("C", ["a_1_2_3", "Z"]) == "C.Z"


def test_r1_contagem_com_multiplas_ocorrencias():
    # 'AAAbb' = 3 - 2 = 1; 'ZZzzz' = 2 - 3 = -1
    assert Strongest_Extension("C", ["ZZzzz", "AAAbb"]) == "C.AAAbb"


def test_r1_letras_nao_ascii_maiusculas_contam_como_upper():
    # 'ÁB' = 2 maiúsculas; 'ab' = -2
    assert Strongest_Extension("C", ["ab", "ÁB"]) == "C.ÁB"


def test_r1_letras_nao_ascii_minusculas_contam_como_lower():
    # 'Á' = 1 maiúscula, 'á' = 1 minúscula -> força 0 para 'Áá'
    # 'Aa' também 0; empate -> primeiro da lista
    assert Strongest_Extension("C", ["Aa", "Áá"]) == "C.Aa"
    # 'áá' = -2, perde para 'A'
    assert Strongest_Extension("C", ["áá", "A"]) == "C.A"


# ---------------------------------------------------------------------------
# R1 — Seleção do mais forte (comparação estrita '>')
# ---------------------------------------------------------------------------

def test_r1_seleciona_o_maior_entre_varios():
    assert Strongest_Extension("C", ["a", "AB", "Abc", "XYZ", "q"]) == "C.XYZ"


def test_r1_primeiro_elemento_e_o_mais_forte():
    assert Strongest_Extension("C", ["ABC", "a", "b"]) == "C.ABC"


def test_r1_ultimo_elemento_e_o_mais_forte():
    assert Strongest_Extension("C", ["a", "b", "ABC"]) == "C.ABC"


def test_r1_elemento_do_meio_e_o_mais_forte():
    assert Strongest_Extension("C", ["a", "ABC", "b"]) == "C.ABC"


# ---------------------------------------------------------------------------
# R1 — Empate: vence o primeiro da lista
# ---------------------------------------------------------------------------

def test_r1_empate_retorna_o_primeiro():
    # Ambos têm força 0
    assert Strongest_Extension("C", ["Ab", "aB"]) == "C.Ab"


def test_r1_empate_entre_dois_com_mesma_forca_positiva():
    assert Strongest_Extension("C", ["AB", "CD"]) == "C.AB"


def test_r1_empate_nao_substitui_pelo_posterior_de_mesma_forca():
    # 'AA' (2) é o primeiro; 'BB' (2) empata e não substitui
    assert Strongest_Extension("C", ["AA", "BB", "a"]) == "C.AA"


def test_r1_empate_em_todos_retorna_primeiro():
    assert Strongest_Extension("C", ["x", "y", "z"]) == "C.x"


def test_r1_empate_com_forca_maior_depois_do_primeiro_empatado():
    # 'A' e 'B' empatam em 1; 'CD' (2) vence
    assert Strongest_Extension("C", ["A", "B", "CD"]) == "C.CD"


# ---------------------------------------------------------------------------
# R1 — Formato da saída: class_name + "." + extensão
# ---------------------------------------------------------------------------

def test_r1_formato_concatena_com_ponto():
    assert Strongest_Extension("Foo", ["Bar"]) == "Foo.Bar"


def test_r1_formato_preserva_nome_da_classe_literal():
    assert Strongest_Extension("my_class", ["XY"]) == "my_class.XY"


def test_r1_formato_preserva_extensao_original_com_caixa_mista():
    assert Strongest_Extension("C", ["SErviNGSliCes"]) == "C.SErviNGSliCes"


def test_r1_nome_de_classe_vazio():
    assert Strongest_Extension("", ["AB"]) == ".AB"


def test_r1_extensao_vazia_como_unica_opcao():
    assert Strongest_Extension("C", [""]) == "C."


def test_r1_extensao_vazia_perde_para_qualquer_outra_com_forca_positiva():
    assert Strongest_Extension("C", ["", "A"]) == "C.A"


def test_r1_extensao_vazia_empata_com_forca_zero_e_vence_por_ser_primeira():
    # '' tem força 0; 'a1' tem força -1; '' é o primeiro e o maior
    assert Strongest_Extension("C", ["", "a1"]) == "C."


def test_r1_extensao_vazia_nao_vence_se_outra_tem_forca_zero_depois():
    # '' força 0 (primeiro); '123' força 0 (empate, não substitui)
    assert Strongest_Extension("C", ["", "123"]) == "C."


# ---------------------------------------------------------------------------
# Entradas inválidas / bordas
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_levanta_indexerror():
    # extensions[0] é acessado diretamente; lista vazia não é tratada
    with pytest.raises(IndexError):
        Strongest_Extension("C", [])


def test_r1_classe_none_gera_typeerror_na_concatenacao():
    with pytest.raises(TypeError):
        Strongest_Extension(None, ["AB"])


def test_r1_extensions_none_levanta_typeerror():
    with pytest.raises(TypeError):
        Strongest_Extension("C", None)


def test_r1_extensao_nao_string_levanta_attributeerror():
    # int não possui isalpha()/isupper()
    with pytest.raises((AttributeError, TypeError)):
        Strongest_Extension("C", [123])


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import Strongest_Extension


def test_r1_and_or_lowercase_nao_deve_contar_como_maiuscula_ordem_invertida():
    # Original: 'ab' = -2, 'A' = 1 -> 'A' vence.
    # Mutante: 'ab' = 2 (todas letras contam), 'A' = 2 -> empate, vence 'ab' (primeiro).
    assert Strongest_Extension("C", ["ab", "A"]) == "C.A"


def test_r1_and_or_minusculas_nao_devem_superar_maiusculas_mistas():
    # Original: 'abcd' = -4, 'AbC' = 1 -> 'AbC' vence.
    # Mutante: 'abcd' = 4, 'AbC' = 3 -> 'abcd' vence.
    assert Strongest_Extension("C", ["abcd", "AbC"]) == "C.AbC"


def test_r1_and_or_extensao_so_minusculas_nao_deve_vencer_zero():
    # Original: 'abc' = -3, 'a1' = -1, 'Z' = 1 -> 'Z'.
    # Mutante: 'abc' = 3 -> vence.
    assert Strongest_Extension("C", ["abc", "Z"]) == "C.Z"


def test_r1_and_or_extensao_so_minusculas_contra_mista_negativa_original():
    # Original: 'xy' = -2, 'Ab' = 0 -> 'Ab'.
    # Mutante: 'xy' = 2 vence o primeiro empate? (2 > 0) -> 'xy'.
    assert Strongest_Extension("C", ["xy", "Ab"]) == "C.Ab"


def test_r1_and_or_nome_com_minusculas_longas_nao_deve_ser_escolhido():
    # Original: 'hello' = -5, 'XY' = 2 -> 'XY'.
    # Mutante: 'hello' = 5 -> 'hello'.
    assert Strongest_Extension("C", ["hello", "XY"]) == "C.XY"


def test_r1_and_or_digitos_e_simbolos_nao_devem_alterar_forca_de_minusculas():
    # Original: 'a_1_2' = -1, 'B' = 1 -> empate, vence o primeiro ('a_1_2').
    # Mutante: 'a_1_2' = 1 -> empate também... usar 'a_1_2_3' vs 'BB':
    # Original: 'a_1_2_3' = -1, 'BB' = 2 -> 'BB'. Mutante: 'a_1_2_3' = 1 -> 'BB'.
    # Ajuste para expor: 'ab_1' original = -2, 'C' = 1 -> 'C'; mutante 'ab_1' = 2 vence? empate -> primeiro.
    assert Strongest_Extension("C", ["ab_1", "C"]) == "C.C"


def test_r1_and_or_minusculas_nao_empatam_com_maiusculas_de_mesmo_tamanho():
    # Original: 'abc' = -3, 'AB' = 2 -> 'AB'.
    # Mutante: 'abc' = 3, 'AB' = 2 -> 'abc'.
    assert Strongest_Extension("C", ["abc", "AB"]) == "C.AB"


def test_r1_and_or_mutante_escolhe_errado_quando_primeiro_e_so_minusculas():
    # Original: 'zz' = -2, 'Q' = 1, 'P' = 1 -> 'Q' ... primeiro com força 1 é 'Q'.
    assert Strongest_Extension("C", ["zz", "Q", "P"]) == "C.Q"


def test_r1_and_or_forca_negativa_original_preservada_em_lista_mista():
    # Original: 'aa' = -2, 'bb' = -2, 'Ca' = 0 -> 'Ca'.
    # Mutante: 'aa' = 2, 'bb' = 2, 'Ca' = 2 -> 'aa' (primeiro empate).
    assert Strongest_Extension("C", ["aa", "bb", "Ca"]) == "C.Ca"


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import Strongest_Extension


def test_r1_and_or_minusculas_nao_devem_vencer_maiuscula_positiva_primeiro_elemento():
    # Original: 'ab' = -2, 'A' = 1 -> 'A'. Mutante: ambas 0 -> 'ab'.
    assert Strongest_Extension("C", ["ab", "A"]) == "C.A"


def test_r1_and_or_so_minusculas_nao_vencem_maiusculas_mesmo_tamanho():
    # Original: 'abc' = -3, 'AB' = 2 -> 'AB'. Mutante: 0 vs 0 -> 'abc'.
    assert Strongest_Extension("C", ["abc", "AB"]) == "C.AB"


def test_r1_and_or_minusculas_negativas_perdem_para_mista_neutra():
    # Original: 'xy' = -2, 'Ab' = 0 -> 'Ab'. Mutante: 0 vs 0 -> 'xy'.
    assert Strongest_Extension("C", ["xy", "Ab"]) == "C.Ab"


def test_r1_and_or_forca_em_lista_com_tres_elementos():
    # Original: 'aB' = 0, 'z' = -1, 'AB' = 2 -> 'AB'. Mutante: todos 0 -> 'aB'.
    assert Strongest_Extension("C", ["aB", "z", "AB"]) == "C.AB"


def test_r1_and_or_minuscula_unica_vs_maiuscula_unica():
    # Original: 'a' = -1, 'B' = 1 -> 'B'. Mutante: 0 vs 0 -> 'a'.
    assert Strongest_Extension("C", ["a", "B"]) == "C.B"
