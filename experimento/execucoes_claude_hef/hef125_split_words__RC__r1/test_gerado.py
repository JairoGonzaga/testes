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
    # Presença de espaço tem prioridade: a vírgula NÃO é separadora aqui.
    assert split_words("Hello, world!") == ["Hello,", "world!"]


def test_r1_multiplos_espacos_consecutivos_sao_colapsados():
    assert split_words("a   b") == ["a", "b"]


def test_r1_espacos_nas_bordas_sao_ignorados():
    assert split_words("  a b  ") == ["a", "b"]


def test_r1_apenas_espacos_retorna_lista_vazia():
    assert split_words("   ") == []


def test_r1_tabulacao_nao_e_espaco_nao_entra_no_primeiro_ramo():
    # " " literal não está presente; sem vírgula cai no contador de letras.
    # 'a' (ord 97, ímpar) não conta; 'b' (98, par) conta -> 1
    assert split_words("a\tb") == 1


def test_r1_quebra_de_linha_nao_e_espaco_literal():
    # Sem " " e sem "," -> contador: 'a'(97) ímpar -> não; 'b'(98) par -> sim
    assert split_words("a\nb") == 1


# ---------------------------------------------------------------------------
# R1 - Caminho 2: sem espaço, com vírgula -> replace(',', ' ').split()
# ---------------------------------------------------------------------------

def test_r1_exemplo_virgula_sem_espaco():
    assert split_words("Hello,world!") == ["Hello", "world!"]


def test_r1_virgula_unica_separa_dois_tokens():
    assert split_words("a,b") == ["a", "b"]


def test_r1_virgulas_consecutivas_nao_geram_tokens_vazios():
    assert split_words("a,,b") == ["a", "b"]


def test_r1_virgula_nas_bordas_nao_gera_tokens_vazios():
    assert split_words(",a,b,") == ["a", "b"]


def test_r1_apenas_virgulas_retorna_lista_vazia():
    assert split_words(",,,") == []


def test_r1_virgula_unica_retorna_lista_vazia():
    assert split_words(",") == []


# ---------------------------------------------------------------------------
# R1 - Caminho 3: sem espaço e sem vírgula -> contagem de minúsculas pares
# (ord(c) % 2 == 0 e c.islower())
# ---------------------------------------------------------------------------

def test_r1_exemplo_abcdef_retorna_3():
    # a(97) b(98)✓ c(99) d(100)✓ e(101) f(102)✓ -> 3
    assert split_words("abcdef") == 3


def test_r1_string_vazia_retorna_zero():
    assert split_words("") == 0


def test_r1_apenas_a_retorna_zero():
    # 'a' = 97, ímpar -> 0
    assert split_words("a") == 0


def test_r1_apenas_b_retorna_um():
    # 'b' = 98, par -> 1
    assert split_words("b") == 1


def test_r1_apenas_z_retorna_zero():
    # 'z' = 122, par -> conta
    assert split_words("z") == 1


def test_r1_alfabeto_minusculo_completo_retorna_13():
    # Pares em ord: b,d,f,h,j,l,n,p,r,t,v,x,z -> 13
    assert split_words("abcdefghijklmnopqrstuvwxyz") == 13


def test_r1_maiusculas_nao_sao_contadas():
    # 'B'(66) é par mas não é minúscula -> 0
    assert split_words("ABCDEF") == 0


def test_r1_digitos_nao_sao_contados():
    # '2'(50) é par mas não é letra minúscula -> 0
    assert split_words("2468") == 0


def test_r1_pontuacao_nao_e_contada():
    # '!'(33) ímpar, '?'(63) ímpar; nenhum conta -> 0
    assert split_words("!?") == 0


def test_r1_mistura_minusculas_maiusculas_digitos_so_minusculas_pares_contam():
    # 'b'(98) conta; 'B' não; '2' não; 'd'(100) conta; 'a'(97) não -> 2
    assert split_words("bB2da") == 2


def test_r1_caracteres_nao_ascii_minusculos_pares_sao_contados():
    # 'é' é minúscula (islower True), ord('é') = 233 ímpar -> 0
    assert split_words("é") == 0
    # 'ä' é minúscula, ord('ä') = 228 par -> 1
    assert split_words("ä") == 1


def test_r1_repeticao_de_letra_par_conta_cada_ocorrencia():
    assert split_words("bbb") == 3


def test_r1_repeticao_de_letra_impar_nao_conta():
    assert split_words("aaa") == 0


# ---------------------------------------------------------------------------
# R1 - Ordem de prioridade entre os ramos
# ---------------------------------------------------------------------------

def test_r1_prioridade_espaco_sobre_virgula_e_contagem():
    # Tem espaço -> split por espaço, não contagem
    assert split_words("abcdef ghi") == ["abcdef", "ghi"]


def test_r1_prioridade_virgula_sobre_contagem():
    # Sem espaço, tem vírgula -> split, não contagem
    assert split_words("abcdef,ghi") == ["abcdef", "ghi"]


# ---------------------------------------------------------------------------
# Entradas inválidas (comportamento atual: lança exceção por tipo)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        split_words(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        split_words(123)


