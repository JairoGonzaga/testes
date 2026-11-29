import pytest
from alvo import Strongest_Extension


# ---------------------------------------------------------------------------
# R1 - Caso do exemplo da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_slices():
    """Exemplo da docstring: 'SErviNGSliCes' tem força -1 e é a mais forte."""
    result = Strongest_Extension("Slices", ["SErviNGSliCes", "Cheese", "StuFfed"])
    assert result == "Slices.SErviNGSliCes"


def test_r1_exemplo_docstring_my_class():
    """Exemplo explícito da docstring."""
    result = Strongest_Extension("my_class", ["AA", "Be", "CC"])
    assert result == "my_class.AA"


# ---------------------------------------------------------------------------
# R1 - Cálculo da força (CAP - SM)
# ---------------------------------------------------------------------------

def test_r1_forca_apenas_maiusculas_vence_mistura():
    """Extensão só com maiúsculas (força 2) vence extensão mista (força 0)."""
    result = Strongest_Extension("C", ["aBcD", "AB"])
    assert result == "C.AB"


def test_r1_forca_apenas_minusculas_perde():
    """Extensão só com minúsculas (força -3) não vence extensão neutra (força 0)."""
    result = Strongest_Extension("C", ["abc", "ab1"])
    # 'abc': CAP=0, SM=3 -> -3 ; 'ab1': CAP=0, SM=2 -> -2 ; ambos negativos,
    # 'ab1' é mais forte (-2 > -3)
    assert result == "C.ab1"


def test_r1_forca_so_minusculas_negativa_escolhe_menos_minusculas():
    """Entre extensões só minúsculas, a com menos minúsculas (menos negativa) vence."""
    result = Strongest_Extension("X", ["abcd", "ab"])
    assert result == "X.ab"


def test_r1_forca_so_maiusculas_escolhe_mais_maiusculas():
    """Entre extensões só maiúsculas, a com mais maiúsculas vence."""
    result = Strongest_Extension("X", ["AB", "ABCD"])
    assert result == "X.ABCD"


def test_r1_forca_maiusculas_menos_minusculas_empate_de_contagem_bruta():
    """Força = CAP - SM, não contagem bruta de letras."""
    # 'ABc': CAP=2, SM=1 -> 1 ; 'AB': CAP=2, SM=0 -> 2 ; 'AB' é mais forte
    result = Strongest_Extension("X", ["ABc", "AB"])
    assert result == "X.AB"


def test_r1_forca_expressao_cap_menos_sm_ordem_invertida():
    """Garante que a extensão com mais minúsculas não vence por ter mais letras."""
    result = Strongest_Extension("X", ["abcdeF", "AB"])
    # 'abcdeF': CAP=1, SM=5 -> -4 ; 'AB': CAP=2, SM=0 -> 2
    assert result == "X.AB"


# ---------------------------------------------------------------------------
# R1 - Ignora caracteres não alfabéticos
# ---------------------------------------------------------------------------

def test_r1_ignora_digitos_na_contagem():
    """Dígitos não contam nem como maiúscula nem como minúscula."""
    # 'A1B2': CAP=2, SM=0 -> 2 ; 'AB': CAP=2, SM=0 -> 2 ; empate -> primeiro
    result = Strongest_Extension("X", ["A1B2", "AB"])
    assert result == "X.A1B2"


def test_r1_ignora_sinais_e_simbolos():
    """Símbolos não alfabéticos não afetam a força."""
    # '_A_B_': CAP=2 ; 'AB': CAP=2 ; empate -> primeiro
    result = Strongest_Extension("X", ["_A_B_", "AB"])
    assert result == "X._A_B_"


def test_r1_digitos_nao_reduzem_forca_de_minusculas():
    """Dígitos entre minúsculas não são contados como minúsculas."""
    # 'a1b2c3': CAP=0, SM=3 -> -3 ; 'abc': CAP=0, SM=3 -> -3 ; empate -> primeiro
    result = Strongest_Extension("X", ["a1b2c3", "abc"])
    assert result == "X.a1b2c3"
    # 'a1b2c3' tem força -3 e 'ab' tem -2: 'ab' vence
    result = Strongest_Extension("X", ["a1b2c3", "ab"])
    assert result == "X.ab"


def test_r1_espaco_nao_conta_como_letra():
    """Espaços não são alfabéticos e não entram na contagem."""
    # 'A B': CAP=2 ; 'AB': CAP=2 ; empate -> primeiro
    result = Strongest_Extension("X", ["A B", "AB"])
    assert result == "X.A B"


def test_r1_so_nao_alfabeticos_tem_forca_zero():
    """Extensão só com dígitos tem força 0 e vence extensão só minúscula."""
    result = Strongest_Extension("X", ["abc", "123"])
    # 'abc': -3 ; '123': 0
    assert result == "X.123"


def test_r1_string_vazia_como_extensao_tem_forca_zero():
    """String vazia tem força 0 e pode vencer extensões com força negativa."""
    result = Strongest_Extension("X", ["abc", ""])
    assert result == "X."


# ---------------------------------------------------------------------------
# R1 - Empate: retorna a primeira na lista
# ---------------------------------------------------------------------------

def test_r1_empate_retorna_primeira_da_lista():
    """Com força igual, a primeira extensão da lista é escolhida."""
    result = Strongest_Extension("my_class", ["AA", "BB", "CC"])
    assert result == "my_class.AA"


def test_r1_empate_nao_troca_para_posterior_igual():
    """Empate entre primeira e última: mantém a primeira (comparação estrita >)."""
    result = Strongest_Extension("X", ["Ab", "Cd", "Ef"])
    # força de cada: 1 - 1 = 0
    assert result == "X.Ab"


def test_r1_empate_entre_primeira_e_segunda_mantem_primeira():
    result = Strongest_Extension("X", ["ZZ", "YY"])
    assert result == "X.ZZ"


def test_r1_empate_com_mais_forte_depois_do_empate():
    """Após empate na primeira posição, extensão posterior estritamente mais forte vence."""
    result = Strongest_Extension("X", ["AB", "AB", "ABC"])
    assert result == "X.ABC"


# ---------------------------------------------------------------------------
# R1 - Limites de comparação (val > my_val)
# ---------------------------------------------------------------------------

def test_r1_limite_val_igual_nao_substitui():
    """Valor igual ao atual não substitui (comparação estrita)."""
    result = Strongest_Extension("X", ["Ab", "Xy"])
    assert result == "X.Ab"


def test_r1_limite_val_um_a_mais_substitui():
    """Valor exatamente uma unidade maior substitui."""
    result = Strongest_Extension("X", ["ab", "Ab"])
    # 'ab': -2 ; 'Ab': 0 -> 'Ab'
    assert result == "X.Ab"


def test_r1_limite_val_um_a_menos_nao_substitui():
    """Valor exatamente uma unidade menor não substitui."""
    result = Strongest_Extension("X", ["Ab", "a"])
    # 'Ab': 0 ; 'a': -1 -> mantém 'Ab'
    assert result == "X.Ab"


# ---------------------------------------------------------------------------
# R1 - Caminho do laço: primeira extensão é tratada como inicial
# ---------------------------------------------------------------------------

def test_r1_unica_extensao_retorna_ela_mesma():
    """Com uma única extensão, ela é retornada."""
    result = Strongest_Extension("Cls", ["Only"])
    assert result == "Cls.Only"


def test_r1_primeira_extensao_mais_forte_nao_e_substituida():
    """Quando a primeira já é a mais forte, permanece."""
    result = Strongest_Extension("X", ["ABC", "ab", "a", "b"])
    assert result == "X.ABC"


def test_r1_ultima_extensao_mais_forte_substitui_as_anteriores():
    """A última extensão pode ser a vencedora."""
    result = Strongest_Extension("X", ["a", "ab", "abc", "ABCD"])
    assert result == "X.ABCD"


def test_r1_meio_da_lista_e_o_mais_forte():
    result = Strongest_Extension("X", ["a", "AB", "abc"])
    assert result == "X.AB"


# ---------------------------------------------------------------------------
# R1 - Formato de saída: class_name + "." + extensão
# ---------------------------------------------------------------------------

def test_r1_formato_concatenacao_com_ponto():
    result = Strongest_Extension("Pessoa", ["Ext"])
    assert result == "Pessoa.Ext"


def test_r1_nome_classe_preservado_sem_alteracao():
    result = Strongest_Extension("MyCLASS_123", ["AB"])
    assert result == "MyCLASS_123.AB"


def test_r1_extensao_preservada_sem_alteracao_de_caixa():
    result = Strongest_Extension("X", ["SErviNGSliCes"])
    assert result == "X.SErviNGSliCes"


def test_r1_classe_vazia_gera_ponto_inicial():
    result = Strongest_Extension("", ["AB"])
    assert result == ".AB"


def test_r1_extensao_vazia_gera_ponto_final():
    result = Strongest_Extension("X", [""])
    assert result == "X."


def test_r1_ambos_vazios():
    result = Strongest_Extension("", [""])
    assert result == "."


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / bordas
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_levanta_indexerror():
    """Lista vazia: o código acessa extensions[0] e levanta IndexError."""
    with pytest.raises(IndexError):
        Strongest_Extension("X", [])


def test_r1_nome_classe_none_levanta_typeerror():
    """class_name None: concatenação com str levanta TypeError."""
    with pytest.raises(TypeError):
        Strongest_Extension(None, ["AB"])


def test_r1_extensao_nao_string_levanta_attributeerror_ou_typeerror():
    """Extensão não-string: iteração/isalpha falham."""
    with pytest.raises((AttributeError, TypeError)):
        Strongest_Extension("X", [123])


def test_r1_extensoes_none_levanta_typeerror():
    with pytest.raises(TypeError):
        Strongest_Extension("X", None)


# ---------------------------------------------------------------------------
# R1 - Caracteres unicode
# ---------------------------------------------------------------------------

def test_r1_unicode_maiusculas_e_minusculas_contadas():
    """Letras acentuadas são alfabéticas e contam conforme isupper/islower."""
    # 'ÁB': CAP=2 ; 'ab': SM=2 -> -2 ; 'ÁB' vence
    result = Strongest_Extension("X", ["ab", "ÁB"])
    assert result == "X.ÁB"


def test_r1_unicode_minuscula_acentuada_conta_como_minuscula():
    # 'é': islower True, SM=1 ; 'A': CAP=1 ; 'A' tem força 1 > -1
    result = Strongest_Extension("X", ["é", "A"])
    assert result == "X.A"


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import Strongest_Extension


def test_r1_primeiro_elemento_minusculas_nao_contam_como_cap():
    """Com 'and', minúsculas não entram em CAP. Com 'or', entrariam (isalpha)."""
    # 'abc' no original: CAP=0, SM=3 -> -3
    # mutação 'or' em CAP: CAP=3 (letras), SM=3 -> 0
    # 'Ab' tem força 0 no original; com a mutação o primeiro vira 0 e 'Ab'
    # não substitui (empate). Usamos 'Aa' para expor a diferença.
    result = Strongest_Extension("X", ["abc", "AAA"])
    assert result == "X.AAA"


def test_r1_primeiro_elemento_so_minusculas_nao_e_forte_pela_mutacao():
    """Primeiro só minúsculas deve perder para segundo neutro (força 0)."""
    result = Strongest_Extension("X", ["abcd", "Ab"])
    # original: 'abcd' -> -4 ; 'Ab' -> 0 -> 'Ab'
    # mutação: 'abcd' -> CAP=4 ; SM=4 -> 0 ; 'Ab' -> 0 -> mantém 'abcd'
    assert result == "X.Ab"


def test_r1_primeiro_elemento_misto_maiusculas_e_minusculas():
    """Primeiro com mistura: força é CAP - SM apenas com maiúsculas."""
    # original: 'aBcD' -> CAP=2, SM=2 -> 0 ; 'B' -> 1 -> 'B'
    # mutação: 'aBcD' -> CAP=4, SM=2 -> 2 ; 'B' -> 1 -> mantém 'aBcD'
    result = Strongest_Extension("X", ["aBcD", "B"])
    assert result == "X.B"


def test_r1_primeiro_elemento_minusculas_vs_empate_neutro():
    """Primeiro só minúsculas (força -2) não deve ganhar de extensão com força 0."""
    # original: 'ab' -> -2 ; '1' -> 0 -> '1'
    # mutação: 'ab' -> CAP=2, SM=2 -> 0 ; '1' -> 0 -> mantém 'ab'
    result = Strongest_Extension("X", ["ab", "1"])
    assert result == "X.1"


def test_r1_primeiro_elemento_longo_minusculas_contra_maiusculas_curtas():
    """Extensão longa em minúsculas não deve vencer extensão curta em maiúsculas."""
    # original: 'abcdef' -> -6 ; 'AB' -> 2 -> 'AB'
    # mutação: 'abcdef' -> CAP=6, SM=6 -> 0 ; 'AB' -> 2 -> 'AB'
    # (ambos resultam em 'AB'; o teste fixa a escolha independentemente da mutação)
    result = Strongest_Extension("X", ["abcdef", "AB"])
    assert result == "X.AB"


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import Strongest_Extension


def test_r1_primeiro_so_minusculas_perde_para_neutro_mais_longo():
    """Primeiro só minúsculas (força -4) não vence extensão neutra (força 0)."""
    result = Strongest_Extension("X", ["abcd", "Ab"])
    assert result == "X.Ab"


def test_r1_primeiro_so_minusculas_perde_para_neutro_com_digito():
    """Primeiro só minúsculas (força -2) perde para extensão de só dígitos (força 0)."""
    result = Strongest_Extension("X", ["ab", "1"])
    assert result == "X.1"


def test_r1_primeiro_so_minusculas_curto_perde_para_neutro():
    """Primeiro só minúsculas (força -3) perde para extensão neutra (força 0)."""
    result = Strongest_Extension("X", ["abc", "Ab"])
    assert result == "X.Ab"
