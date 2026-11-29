import pytest
from alvo import split_words


# ---------------------------------------------------------------------------
# R1 - Caminho 1: texto com espaço -> split() por whitespace
# ---------------------------------------------------------------------------

def test_r1_exemplo_espaco_com_exclamacao():
    assert split_words("Hello world!") == ["Hello", "world!"]


def test_r1_espaco_simples_duas_palavras():
    assert split_words("abc def") == ["abc", "def"]


def test_r1_espaco_com_virgula_nao_separa_por_virgula():
    # Há espaço, então a vírgula NÃO é separador.
    assert split_words("Hello,world! foo") == ["Hello,world!", "foo"]


def test_r1_multiplos_espacos_consecutivos_sao_colapsados():
    assert split_words("a   b") == ["a", "b"]


def test_r1_espacos_no_inicio_e_fim_sao_ignorados():
    assert split_words("  a b  ") == ["a", "b"]


def test_r1_tabs_e_newlines_nao_sao_considerados_separador_quando_nao_ha_espaco():
    # " " não está em "a\tb\nc": cai no caminho de vírgula/contagem, não no split().
    assert split_words("a\tb\nc") == 0


def test_r1_apenas_espaco_retorna_lista_vazia():
    assert split_words(" ") == []


def test_r1_apenas_espacos_multiplos_retorna_lista_vazia():
    assert split_words("   ") == []


def test_r1_espaco_unico_entre_palavras_maiusculas():
    assert split_words("ABC DEF") == ["ABC", "DEF"]


def test_r1_palavra_unica_com_espaco_final():
    assert split_words("hello ") == ["hello"]


# ---------------------------------------------------------------------------
# R1 - Caminho 2: sem espaço, com vírgula -> replace(',', ' ').split()
# ---------------------------------------------------------------------------

def test_r1_exemplo_virgula_sem_espaco():
    assert split_words("Hello,world!") == ["Hello", "world!"]


def test_r1_virgulas_consecutivas_sao_colapsadas():
    assert split_words("a,,b") == ["a", "b"]


def test_r1_virgula_no_inicio_e_fim_ignorada():
    assert split_words(",a,b,") == ["a", "b"]


def test_r1_apenas_virgulas_retorna_lista_vazia():
    assert split_words(",,,") == []


def test_r1_uma_unica_virgula_retorna_lista_vazia():
    assert split_words(",") == []


def test_r1_virgula_tres_partes():
    assert split_words("x,y,z") == ["x", "y", "z"]


def test_r1_virgula_com_maiusculas_preservadas():
    assert split_words("Alpha,Beta") == ["Alpha", "Beta"]


# ---------------------------------------------------------------------------
# R1 - Caminho 3: sem espaço e sem vírgula -> contagem de letras minúsculas
# com ord(c) par (ord(c) % 2 == 0 e c.islower())
# ---------------------------------------------------------------------------

def test_r1_exemplo_abcdef_retorna_3():
    # a(97) ímpar, b(98) par, c(99) ímpar, d(100) par, e(101) ímpar, f(102) par
    # pares: b, d, f -> 3
    assert split_words("abcdef") == 3


def test_r1_string_vazia_retorna_zero():
    assert split_words("") == 0


def test_r1_apenas_uma_letra_par_retorna_1():
    # 'b' = 98 (par)
    assert split_words("b") == 1


def test_r1_apenas_uma_letra_impar_retorna_0():
    # 'a' = 97 (ímpar)
    assert split_words("a") == 0


def test_r1_limite_inferior_a_ord_97_impar_nao_conta():
    assert split_words("a") == 0


def test_r1_limite_superior_z_ord_122_par_conta():
    # 'z' = 122 (par)
    assert split_words("z") == 1


def test_r1_intervalo_completo_alfabeto_minusculo():
    # pares entre 'a'(97) e 'z'(122): b,d,f,h,j,l,n,p,r,t,v,x,z -> 13
    assert split_words("abcdefghijklmnopqrstuvwxyz") == 13


def test_r1_maiusculas_nao_contam():
    # 'B'(66) e 'D'(68) são pares mas não são minúsculas
    assert split_words("BDF") == 0


def test_r1_mistura_maiusculas_e_minusculas_conta_apenas_minusculas_pares():
    # minúsculas pares: b(98), d(100) ; 'B' e 'D' são ignoradas
    assert split_words("BbDd") == 2


def test_r1_digitos_nao_contam():
    assert split_words("12345") == 0


def test_r1_simbolos_nao_contam():
    assert split_words("!@#$%") == 0


def test_r1_letras_pares_repetidas_contam_cada_ocorrencia():
    # 'bbb' -> 3 ocorrências de 'b' (par)
    assert split_words("bbb") == 3


def test_r1_letras_impares_repetidas_nao_contam():
    assert split_words("aaaa") == 0


def test_r1_letra_nao_ascii_minuscula_nao_conta():
    # 'é' é minúscula mas ord('é') = 233 (ímpar) -> não conta
    assert split_words("é") == 0


def test_r1_letra_nao_ascii_minuscula_par_conta():
    # 'ê' = 234 (par) e islower() True -> conta
    assert split_words("ê") == 1


def test_r1_caminho_contagem_nao_retorna_lista():
    result = split_words("abcdef")
    assert isinstance(result, int)
    assert not isinstance(result, list)


# ---------------------------------------------------------------------------
# Precedência entre caminhos (fixa a ordem de decisão do código)
# ---------------------------------------------------------------------------

def test_r1_precedencia_espaco_sobre_virgula():
    # Tem espaço e vírgula: vai pelo caminho do espaço.
    assert split_words("a,b c") == ["a,b", "c"]


def test_r1_precedencia_virgula_sobre_contagem():
    # Tem vírgula e letras minúsculas pares: vai pelo caminho da vírgula.
    assert split_words("b,d") == ["b", "d"]


def test_r1_precedencia_espaco_sobre_contagem():
    # Tem espaço e letras minúsculas pares: vai pelo caminho do espaço.
    assert split_words("bd f") == ["bd", "f"]


# ---------------------------------------------------------------------------
# Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        split_words(None)


def test_r1_entrada_int_levanta_type_error():
    with pytest.raises(TypeError):
        split_words(123)


def test_r1_entrada_lista_levanta_type_error():
    with pytest.raises(TypeError):
        split_words(["a", "b"])
