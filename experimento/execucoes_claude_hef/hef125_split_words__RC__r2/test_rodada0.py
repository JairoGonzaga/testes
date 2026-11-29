import pytest
from alvo import split_words


# ---------------------------------------------------------------------------
# R1 - Caminho 1: texto com espaço -> split() por whitespace
# ---------------------------------------------------------------------------

def test_r1_exemplo_espaco_com_exclamacao():
    assert split_words("Hello world!") == ["Hello", "world!"]


def test_r1_espaco_simples_duas_palavras():
    assert split_words("abc def") == ["abc", "def"]


def test_r1_espaco_com_virgula_prioriza_espaco():
    # Havendo espaço, a vírgula NÃO é usada como separador
    assert split_words("Hello, world!") == ["Hello,", "world!"]


def test_r1_multiplos_espacos_consecutivos_sao_colapsados():
    assert split_words("a   b") == ["a", "b"]


def test_r1_espaco_no_inicio_e_fim_removido():
    assert split_words("  abc def  ") == ["abc", "def"]


def test_r1_apenas_espacos_retorna_lista_vazia():
    assert split_words("   ") == []


def test_r1_tabs_e_newlines_nao_sao_separadores_quando_nao_ha_espaco():
    # Sem o caractere ' ', o código cai no caminho 2 ou 3, não usa split() amplo.
    # Aqui há ' ' presente, então split() separa também por \t e \n.
    assert split_words("a\tb c") == ["a", "b", "c"]


def test_r1_espaco_unico_retorna_lista_com_duas_partes():
    assert split_words("x y") == ["x", "y"]


def test_r1_palavra_com_numero_e_pontuacao_preservada():
    assert split_words("abc123 def!?") == ["abc123", "def!?"]


# ---------------------------------------------------------------------------
# R1 - Caminho 2: sem espaço, com vírgula -> substitui ',' por ' ' e split()
# ---------------------------------------------------------------------------

def test_r1_exemplo_virgula_sem_espaco():
    assert split_words("Hello,world!") == ["Hello", "world!"]


def test_r1_virgula_unica_sem_espaco():
    assert split_words("a,b") == ["a", "b"]


def test_r1_multiplas_virgulas_consecutivas_sao_colapsadas():
    assert split_words("a,,b") == ["a", "b"]


def test_r1_virgula_no_inicio_e_fim_ignorada():
    assert split_words(",a,b,") == ["a", "b"]


def test_r1_somente_virgulas_retorna_lista_vazia():
    assert split_words(",,,") == []


def test_r1_virgula_com_palavras_maiusculas_e_pontuacao():
    assert split_words("ABC,DEF,GHI!") == ["ABC", "DEF", "GHI!"]


def test_r1_virgula_sem_espaco_preserva_numeros():
    assert split_words("1,22,333") == ["1", "22", "333"]


# ---------------------------------------------------------------------------
# R1 - Caminho 3: sem espaço e sem vírgula -> contagem de minúsculas pares
# (ord(c) % 2 == 0 e c.islower())
# ---------------------------------------------------------------------------

def test_r1_exemplo_abcdef_retorna_3():
    assert split_words("abcdef") == 3


def test_r1_string_vazia_retorna_zero():
    # Sem espaço e sem vírgula -> caminho 3 -> contagem = 0
    assert split_words("") == 0


def test_r1_somente_letra_a_minuscula_retorna_1():
    # ord('a') = 97 (ímpar) -> não conta? Verificação: 97 % 2 == 1 -> não conta
    # Mantém o comportamento atual: 'a' não entra.
    assert split_words("a") == 0


def test_r1_somente_letra_b_minuscula_retorna_1():
    # ord('b') = 98 (par) -> conta
    assert split_words("b") == 1


def test_r1_letras_minusculas_pares_em_ord_sao_contadas():
    # b=98, d=100, f=102 -> pares
    assert split_words("bdf") == 3


def test_r1_letras_minusculas_impares_em_ord_nao_sao_contadas():
    # a=97, c=99, e=101 -> ímpares
    assert split_words("ace") == 0


def test_r1_mistura_pares_e_impares_conta_so_pares():
    # a(ímpar) b(par) c(ímpar) d(par) e(ímpar) f(par) -> 3
    assert split_words("abcdef") == 3


def test_r1_maiusculas_nao_sao_contadas():
    # 'A'..'F' não são lower -> 0
    assert split_words("ABCDEF") == 0


def test_r1_digitos_nao_sao_contados():
    assert split_words("2468") == 0


def test_r1_pontuacao_nao_e_contada_no_caminho_3():
    assert split_words("!@#$%") == 0


def test_r1_caminho3_com_maiusculas_e_minusculas_misturadas():
    # b(par) B(maiúscula, ignorada) d(par) D(ignorada) -> 2
    assert split_words("bBdD") == 2


def test_r1_caminho3_limite_ultima_letra_z():
    # ord('z') = 122 (par) -> conta; ord('y') = 121 (ímpar) -> não
    assert split_words("yz") == 1


def test_r1_caminho3_alfabeto_completo_minusculo():
    # Pares de ord em 'a'..'z': b,d,f,h,j,l,n,p,r,t,v,x,z -> 13
    assert split_words("abcdefghijklmnopqrstuvwxyz") == 13


def test_r1_caminho3_repetido_conta_cada_ocorrencia():
    assert split_words("bbbb") == 4


def test_r1_caminho3_caracteres_acentuados_minusculos():
    # 'é' (U+00E9 = 233, ímpar) não conta; 'ç' (231, ímpar) não conta
    assert split_words("éç") == 0


def test_r1_caminho3_acentuado_par_e_contado():
    # 'ê' (U+00EA = 234, par) é lower -> conta
    assert split_words("ê") == 1


# ---------------------------------------------------------------------------
# R1 - Valores-limite de precedência entre os caminhos
# ---------------------------------------------------------------------------

def test_r1_precedencia_espaco_sobre_virgula_e_sobre_contagem():
    # Tem espaço -> retorna lista, mesmo com vírgulas e letras pares
    assert split_words("b,d f") == ["b,d", "f"]


def test_r1_precedencia_virgula_sobre_contagem():
    # Sem espaço, tem vírgula -> lista, mesmo com letras pares
    assert split_words("bd,f") == ["bd", "f"]


def test_r1_sem_espaco_sem_virgula_retorna_inteiro_nao_lista():
    result = split_words("bd")
    assert isinstance(result, int)
    assert result == 2


def test_r1_com_virgula_retorna_lista_nao_inteiro():
    result = split_words("bd,")
    assert isinstance(result, list)
    assert result == ["bd"]


def test_r1_com_espaco_retorna_lista_nao_inteiro():
    result = split_words("bd ")
    assert isinstance(result, list)
    assert result == ["bd"]


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        split_words(None)


def test_r1_entrada_int_levanta_type_error():
    with pytest.raises(TypeError):
        split_words(123)


