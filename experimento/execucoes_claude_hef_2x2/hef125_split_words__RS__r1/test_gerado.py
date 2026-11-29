import pytest
from alvo import split_words


# ---------------------------------------------------------------------------
# R1 — Caminho 1: texto contendo espaço -> split() por whitespace
# ---------------------------------------------------------------------------

def test_r1_exemplo_espaco_com_exclamacao():
    # Exemplo da docstring
    assert split_words("Hello world!") == ["Hello", "world!"]


def test_r1_espaco_simples_duas_palavras():
    assert split_words("abc def") == ["abc", "def"]


def test_r1_espaco_com_virgula_presente_prioriza_espaco():
    # Com espaço presente, vírgulas NÃO são separadores
    assert split_words("a,b c,d") == ["a,b", "c,d"]


def test_r1_espaco_com_muitos_espacos_consecutivos():
    # str.split() sem argumento colapsa espaços consecutivos
    assert split_words("a   b") == ["a", "b"]


def test_r1_espaco_no_inicio_e_fim():
    assert split_words("  a b  ") == ["a", "b"]


def test_r1_apenas_espacos_retorna_lista_vazia():
    assert split_words("   ") == []


def test_r1_espaco_unico_retorna_lista_vazia():
    assert split_words(" ") == []


def test_r1_tabulacao_nao_conta_como_espaco():
    # O código verifica apenas o caractere " " (espaço literal).
    # Sem espaço e sem vírgula, cai no caminho 3 (contagem).
    # 'a', 'b' minúsculos: ord('a')=97 (ímpar), ord('b')=98 (par) -> só 'b' conta
    assert split_words("a\tb") == 1


def test_r1_quebra_de_linha_nao_conta_como_espaco():
    # '\n' não é ' ': sem vírgula, cai na contagem.
    # 'a'(97, ímpar) não conta; 'b'(98, par) conta -> 1
    assert split_words("a\nb") == 1


# ---------------------------------------------------------------------------
# R1 — Caminho 2: sem espaço, mas com vírgula -> troca ',' por ' ' e split
# ---------------------------------------------------------------------------

def test_r1_exemplo_virgula_sem_espaco():
    # Exemplo da docstring
    assert split_words("Hello,world!") == ["Hello", "world!"]


def test_r1_virgula_simples():
    assert split_words("abc,def") == ["abc", "def"]


def test_r1_virgulas_consecutivas_nao_geram_vazios():
    # replace(',', ' ') seguido de split() colapsa vírgulas consecutivas
    assert split_words("a,,b") == ["a", "b"]


def test_r1_virgula_no_inicio_e_fim():
    assert split_words(",a,b,") == ["a", "b"]


def test_r1_apenas_virgulas_retorna_lista_vazia():
    assert split_words(",,,") == []


def test_r1_virgula_unica_retorna_lista_vazia():
    assert split_words(",") == []


def test_r1_multiplas_palavras_separadas_por_virgula():
    assert split_words("um,dois,tres") == ["um", "dois", "tres"]


# ---------------------------------------------------------------------------
# R1 — Caminho 3: sem espaço e sem vírgula -> contagem de letras minúsculas
#      com ord(c) par (ord(c) % 2 == 0), que equivale a índice alfabético ímpar
# ---------------------------------------------------------------------------

def test_r1_exemplo_abcdef_contagem():
    # Exemplo da docstring: a(97), c(99), e(101) são ímpares -> ord%2==0 não; 
    # b(98), d(100), f(102) são pares -> 3
    assert split_words("abcdef") == 3


def test_r1_string_vazia_retorna_zero():
    # Caminho 3 com entrada vazia: nenhuma letra -> 0 (int, não lista)
    assert split_words("") == 0


def test_r1_contagem_retorna_inteiro_nao_lista():
    resultado = split_words("abcdef")
    assert isinstance(resultado, int)
    assert not isinstance(resultado, list)


def test_r1_apenas_letra_b_conta_um():
    # ord('b') = 98 (par) -> conta
    assert split_words("b") == 1


def test_r1_apenas_letra_a_nao_conta():
    # ord('a') = 97 (ímpar) -> não conta
    assert split_words("a") == 0


def test_r1_limite_inferior_a_nao_conta():
    assert split_words("a") == 0


def test_r1_limite_superior_z_nao_conta():
    # ord('z') = 122 (par) -> conta
    assert split_words("z") == 1


def test_r1_limite_y_nao_conta():
    # ord('y') = 121 (ímpar) -> não conta
    assert split_words("y") == 0


def test_r1_alfabeto_completo_minusculas():
    # Pares em ord: b,d,f,h,j,l,n,p,r,t,v,x,z = 13 letras
    assert split_words("abcdefghijklmnopqrstuvwxyz") == 13


def test_r1_maiusculas_nao_contam():
    # islower() é False para maiúsculas -> ignoradas
    assert split_words("ABCDEF") == 0


def test_r1_maiusculas_misturadas_so_minusculas_contam():
    # 'b','d','f' minúsculas e pares -> 3; maiúsculas ignoradas
    assert split_words("AbCdEf") == 3


def test_r1_digitos_nao_contam():
    assert split_words("123456") == 0


def test_r1_digitos_e_letras_so_letras_minusculas_contam():
    # 'b' (98) conta, 'd' (100) conta, '1','2' ignorados -> 2
    assert split_words("1b2d") == 2


def test_r1_caracteres_especiais_nao_contam():
    # '!' não é lower; sem espaço/vírgula, cai na contagem -> 0
    assert split_words("!@#$%") == 0


def test_r1_contagem_com_caracteres_nao_alfabeticos_misturados():
    # 'b','d' contam; '!' ignorado -> 2
    assert split_words("b!d") == 2


def test_r1_contagem_letra_acentuada_minuscula():
    # 'é' (233, ímpar) é islower() True, mas ord%2 != 0 -> não conta
    assert split_words("é") == 0


def test_r1_contagem_letra_acentuada_minuscula_par():
    # 'ê' = 234 (par) e islower() True -> conta
    assert split_words("ê") == 1


def test_r1_contagem_repetida_conta_todas_ocorrencias():
    # 'bbbb' -> 4 ocorrências de 'b' (par)
    assert split_words("bbbb") == 4


def test_r1_contagem_ignora_ordem_das_letras():
    assert split_words("fedcba") == 3


# ---------------------------------------------------------------------------
# R1 — Prioridade entre os caminhos (limites das comparações do if/elif)
# ---------------------------------------------------------------------------

def test_r1_prioridade_espaco_sobre_virgula_e_contagem():
    # Tem espaço -> caminho 1, mesmo com vírgula e letras minúsculas pares
    assert split_words("b,d f") == ["b,d", "f"]


def test_r1_prioridade_virgula_sobre_contagem():
    # Sem espaço, mas com vírgula -> caminho 2, não contagem
    assert split_words("b,d") == ["b", "d"]


def test_r1_so_virgula_nao_vai_para_contagem():
    # Vírgula presente impede o caminho 3 mesmo sem letras
    assert split_words(",") == []


def test_r1_so_espaco_nao_vai_para_contagem():
    # Espaço presente impede o caminho 3 mesmo sem letras
    assert split_words(" ") == []


# ---------------------------------------------------------------------------
# R1 — Tipos de retorno (fixação do comportamento de tipo)
# ---------------------------------------------------------------------------

def test_r1_retorno_lista_quando_ha_espaco():
    assert isinstance(split_words("a b"), list)


def test_r1_retorno_lista_quando_ha_virgula():
    assert isinstance(split_words("a,b"), list)


def test_r1_retorno_int_quando_sem_separadores():
    assert isinstance(split_words("ab"), int)


# ---------------------------------------------------------------------------
# Entradas inválidas (o código não as trata explicitamente)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        split_words(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        split_words(123)


def test_r1_entrada_lista_levanta_type_error_em_operacao_de_string():
    # " " in [...] é válido (checa elementos), mas .split() de lista não existe
    # ou .replace não existe -> AttributeError/TypeError conforme o caminho
    with pytest.raises((AttributeError, TypeError)):
        split_words(["a", "b"])
