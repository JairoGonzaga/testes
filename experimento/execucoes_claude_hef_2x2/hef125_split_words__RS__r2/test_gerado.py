import pytest
from alvo import split_words


# ---------------------------------------------------------------------------
# R1 - Caminho 1: texto com espaço -> split() por whitespace
# ---------------------------------------------------------------------------

def test_r1_exemplo_espaco_com_exclamacao():
    assert split_words("Hello world!") == ["Hello", "world!"]


def test_r1_espaco_simples_duas_palavras():
    assert split_words("abc def") == ["abc", "def"]


def test_r1_espaco_com_virgula_prefere_espaco():
    # Presença de espaço tem prioridade: vírgula não é separador aqui
    assert split_words("Hello,world! foo") == ["Hello,world!", "foo"]


def test_r1_espaco_no_meio_com_virgulas_mantidas():
    assert split_words("a,b c,d") == ["a,b", "c,d"]


def test_r1_multiplos_espacos_consecutivos_sao_colapsados():
    assert split_words("a   b") == ["a", "b"]


def test_r1_espaco_no_inicio_e_fim_ignorado():
    assert split_words("  abc def  ") == ["abc", "def"]


def test_r1_apenas_espacos_retorna_lista_vazia():
    assert split_words("   ") == []


def test_r1_um_unico_espaco_retorna_lista_vazia():
    assert split_words(" ") == []


def test_r1_tabulacao_nao_e_espaco_literal():
    # O código testa " " (espaço literal), não whitespace genérico:
    # sem espaço literal e sem vírgula, cai no ramo de contagem.
    assert split_words("a\tb") == 0


def test_r1_quebra_de_linha_nao_e_espaco_literal():
    assert split_words("ab\ncd") == 0


def test_r1_espaco_com_palavras_maiusculas_mantem_caixa():
    assert split_words("Hello World") == ["Hello", "World"]


def test_r1_espaco_com_caracteres_especiais():
    assert split_words("a@b #c $d") == ["a@b", "#c", "$d"]


# ---------------------------------------------------------------------------
# R1 - Caminho 2: sem espaço, com vírgula -> troca ',' por ' ' e split()
# ---------------------------------------------------------------------------

def test_r1_exemplo_virgula_sem_espaco():
    assert split_words("Hello,world!") == ["Hello", "world!"]


def test_r1_virgula_simples():
    assert split_words("a,b") == ["a", "b"]


def test_r1_virgulas_consecutivas_geram_separacao_vazia_colapsada():
    # ',,' vira '  ' e split() descarta vazios
    assert split_words("a,,b") == ["a", "b"]


def test_r1_virgula_no_inicio_e_fim():
    assert split_words(",a,b,") == ["a", "b"]


def test_r1_apenas_virgulas_retorna_lista_vazia():
    assert split_words(",,,") == []


def test_r1_virgula_unica_retorna_lista_vazia():
    assert split_words(",") == []


def test_r1_virgula_com_maiusculas_mantem_caixa():
    assert split_words("Hello,World") == ["Hello", "World"]


def test_r1_muitas_palavras_separadas_por_virgula():
    assert split_words("um,dois,tres,quatro") == ["um", "dois", "tres", "quatro"]


# ---------------------------------------------------------------------------
# R1 - Caminho 3: sem espaço e sem vírgula -> contagem de letras minúsculas
#      de ord par (ord(i) % 2 == 0), i.e. 'a'=97 ímpar NÃO conta, 'b'=98 conta
# ---------------------------------------------------------------------------

def test_r1_exemplo_abcdef_retorna_3():
    # Código atual: letras minúsculas com ord par: b(98), d(100), f(102) -> 3
    assert split_words("abcdef") == 3


def test_r1_string_vazia_retorna_zero():
    assert split_words("") == 0


def test_r1_apenas_a_retorna_zero():
    # 'a' = 97, ímpar
    assert split_words("a") == 0


def test_r1_apenas_b_retorna_um():
    # 'b' = 98, par
    assert split_words("b") == 1


def test_r1_alfabeto_completo_minusculas():
    # Pares em ord: b,d,f,h,j,l,n,p,r,t,v,x,z -> 13
    assert split_words("abcdefghijklmnopqrstuvwxyz") == 13


def test_r1_apenas_digitos_retorna_zero():
    assert split_words("0123456789") == 0


def test_r1_apenas_maiusculas_retorna_zero():
    # islower() é False para maiúsculas
    assert split_words("ABCDEF") == 0


def test_r1_maiusculas_nao_contam_mesmo_com_ord_par():
    # 'B' = 66 par, mas não é minúscula
    assert split_words("BDF") == 0


def test_r1_minusculas_misturadas_com_maiusculas_contam_so_minusculas():
    # b(98) par, D maiúscula ignorada, f(102) par -> 2
    assert split_words("bDf") == 2


def test_r1_caracteres_nao_letra_sem_separadores_ignorados():
    # '!' e '@' não são lower
    assert split_words("b!d@f") == 3


def test_r1_repeticao_de_letra_par_conta_cada_ocorrencia():
    assert split_words("bbb") == 3


def test_r1_repeticao_de_letra_impar_nao_conta():
    assert split_words("aaaa") == 0


def test_r1_letras_acentuadas_minusculas():
    # 'é' é lower (ord 233, ímpar) -> não conta; 'ç' ord 231 ímpar -> não conta
    assert split_words("éç") == 0


def test_r1_acentuada_com_ord_par_conta():
    # 'ê' = 234, par e minúscula -> conta
    assert split_words("ê") == 1


# ---------------------------------------------------------------------------
# R1 - Precedência entre ramos (espaço > vírgula > contagem)
# ---------------------------------------------------------------------------

def test_r1_precedencia_espaco_sobre_virgula():
    assert split_words("a,b c") == ["a,b", "c"]


def test_r1_precedencia_virgula_sobre_contagem():
    # Com vírgula presente, não se conta letras
    assert split_words("bdf,h") == ["bdf", "h"]


# ---------------------------------------------------------------------------
# Entradas inválidas: o código não as trata explicitamente
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        split_words(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        split_words(123)


def test_r1_entrada_lista_levanta_type_error():
    # `" " in list` é válido, mas list não tem .split() com a mesma semântica
    # e o ramo de contagem itera elementos: ["ab"] -> i.islower() falha
    with pytest.raises(AttributeError):
        split_words(["ab"])
