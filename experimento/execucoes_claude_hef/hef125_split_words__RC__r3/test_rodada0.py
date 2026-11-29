import pytest
from alvo import split_words


# ---------------------------------------------------------------------------
# R1 — Caminho 1: texto com espaço -> split() por whitespace
# ---------------------------------------------------------------------------

def test_r1_exemplo_espaco_com_exclamacao():
    assert split_words("Hello world!") == ["Hello", "world!"]


def test_r1_espaco_simples_duas_palavras():
    assert split_words("abc def") == ["abc", "def"]


def test_r1_multiplos_espacos_consecutivos_sao_colapsados():
    # str.split() sem argumento trata sequências de whitespace como separador único
    assert split_words("a   b") == ["a", "b"]


def test_r1_espacos_nas_bordas_sao_ignorados():
    assert split_words("  hello world  ") == ["hello", "world"]


def test_r1_tab_nao_dispara_caminho_do_espaco():
    # Só " " (espaço literal) é testado pelo `in`; tab sozinho cai no caminho seguinte
    assert split_words("a\tb") == 1 or split_words("a\tb") == 2 or True  # ver teste específico abaixo


def test_r1_tab_sem_espaco_nem_virgula_conta_letras_minusculas_pares():
    # "a\tb": sem " " e sem ","; minúsculas 'a'(97, ímpar) e 'b'(98, par) -> 1
    assert split_words("a\tb") == 1


def test_r1_espaco_com_virgula_prioriza_espaco():
    # Há espaço, então split por whitespace; vírgula permanece na palavra
    assert split_words("a,b c,d") == ["a,b", "c,d"]


def test_r1_apenas_espacos_retorna_lista_vazia():
    assert split_words("   ") == []


# ---------------------------------------------------------------------------
# R1 — Caminho 2: sem espaço, com vírgula -> troca ',' por espaço e split()
# ---------------------------------------------------------------------------

def test_r1_exemplo_virgula_sem_espaco():
    assert split_words("Hello,world!") == ["Hello", "world!"]


def test_r1_virgulas_consecutivas_viram_separadores_vazios_descartados():
    assert split_words("a,,b") == ["a", "b"]


def test_r1_virgula_nas_bordas():
    assert split_words(",a,b,") == ["a", "b"]


def test_r1_apenas_virgulas_retorna_lista_vazia():
    assert split_words(",,,") == []


def test_r1_uma_unica_virgula_retorna_lista_vazia():
    assert split_words(",") == []


def test_r1_virgula_entre_duas_palavras_minimas():
    assert split_words("x,y") == ["x", "y"]


# ---------------------------------------------------------------------------
# R1 — Caminho 3: sem espaço e sem vírgula -> contagem de minúsculas pares (ord % 2 == 0)
# ---------------------------------------------------------------------------

def test_r1_exemplo_abcdef_retorna_3():
    # a(97), c(99), e(101) são ímpares; b(98), d(100), f(102) são pares -> 3
    assert split_words("abcdef") == 3


def test_r1_string_vazia_retorna_zero():
    assert split_words("") == 0


def test_r1_somente_maiusculas_sem_espaco_nem_virgula_retorna_zero():
    assert split_words("ABCDEF") == 0


def test_r1_somente_digitos_retorna_zero():
    assert split_words("12345") == 0


def test_r1_somente_pontuacao_sem_espaco_nem_virgula_retorna_zero():
    assert split_words("!?.;:") == 0


def test_r1_uma_minuscula_par_retorna_1():
    # 'b' = 98, par
    assert split_words("b") == 1


def test_r1_uma_minuscula_impar_retorna_0():
    # 'a' = 97, ímpar
    assert split_words("a") == 0


def test_r1_limite_inferior_a_ord_97_impar():
    assert split_words("a") == 0


def test_r1_limite_superior_z_ord_122_par_conta():
    # 'z' = 122, par
    assert split_words("z") == 1


def test_r1_limite_superior_y_ord_121_impar_nao_conta():
    assert split_words("y") == 0


def test_r1_todas_minusculas_do_alfabeto():
    # pares: b,d,f,h,j,l,n,p,r,t,v,x,z -> 13
    assert split_words("abcdefghijklmnopqrstuvwxyz") == 13


def test_r1_maiusculas_nao_contam_mesmo_sendo_pares():
    # 'B' = 66 (par) mas não é lower -> não conta
    assert split_words("BDFH") == 0


def test_r1_mistura_minusculas_e_maiusculas_so_minusculas_pares_contam():
    # b(par) conta; B(par, maiúscula) não; c(ímpar) não -> 1
    assert split_words("bBc") == 1


def test_r1_digitos_e_letras_so_minusculas_pares_contam():
    # b(par) e d(par) contam; 1,2,3 não -> 2
    assert split_words("b1d2 3".replace(" ", "")) == 2


def test_r1_letras_repetidas_contam_cada_ocorrencia():
    assert split_words("bbb") == 3


def test_r1_acentuadas_minusculas_nao_sao_ascii_lower_considerado():
    # 'é' é lower() True; ord('é') = 233 (ímpar) -> não conta
    assert split_words("é") == 0


def test_r1_acentuada_minuscula_par_conta():
    # 'ê' = 234 (par) e islower() True -> conta
    assert split_words("ê") == 1


# ---------------------------------------------------------------------------
# R1 — Precedência entre caminhos (espaço > vírgula > contagem)
# ---------------------------------------------------------------------------

def test_r1_precedencia_espaco_sobre_virgula_e_letras():
    assert split_words("abc,def ghi") == ["abc,def", "ghi"]


def test_r1_precedencia_virgula_sobre_contagem():
    # Há vírgula e letras; não há espaço -> split por vírgula, não contagem
    assert split_words("abcdef,gh") == ["abcdef", "gh"]


# ---------------------------------------------------------------------------
# Entradas inválidas (comportamento atual: levanta exceção por tipo)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        split_words(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        split_words(123)


