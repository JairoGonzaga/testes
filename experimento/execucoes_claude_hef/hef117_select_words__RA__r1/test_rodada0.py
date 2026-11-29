import pytest
from alvo import select_words


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_exemplo_mary_had_little_lamb_n4():
    assert select_words("Mary had a little lamb", 4) == ["little"]


def test_r1_exemplo_mary_had_little_lamb_n3():
    assert select_words("Mary had a little lamb", 3) == ["Mary", "lamb"]


def test_r1_exemplo_simple_white_space_n2_sem_resultados():
    assert select_words("simple white space", 2) == []


def test_r1_exemplo_hello_world_n4():
    assert select_words("Hello world", 4) == ["world"]


def test_r1_exemplo_uncle_sam_n3():
    assert select_words("Uncle sam", 3) == ["Uncle"]


# ---------------------------------------------------------------------------
# R1 - Caminho: string vazia (retorno antecipado implícito: laço não executa)
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_lista_vazia():
    assert select_words("", 3) == []


def test_r1_string_vazia_com_n_zero_retorna_lista_vazia():
    assert select_words("", 0) == []


# ---------------------------------------------------------------------------
# R1 - Caminho: apenas espaços (split() não gera palavras)
# ---------------------------------------------------------------------------

def test_r1_somente_espacos_retorna_lista_vazia():
    assert select_words("     ", 1) == []


# ---------------------------------------------------------------------------
# R1 - Valores-limite de n (contagem de consoantes)
# ---------------------------------------------------------------------------

def test_r1_n_zero_seleciona_palavras_so_com_vogais():
    # "aeiou" não tem consoantes; "bca" tem 2
    assert select_words("aeiou bca", 0) == ["aeiou"]


def test_r1_n_zero_sem_palavras_so_vogais_retorna_vazio():
    assert select_words("bca xyz", 0) == []


def test_r1_n_maior_que_tamanho_da_palavra_retorna_vazio():
    assert select_words("cat", 4) == []


def test_r1_n_igual_ao_tamanho_da_palavra_consoantes_todas():
    # "bcd" tem 3 consoantes, tamanho 3
    assert select_words("bcd", 3) == ["bcd"]


def test_r1_n_negativo_retorna_vazio():
    # Nenhuma contagem é negativa, portanto nada é selecionado
    assert select_words("Mary had a little lamb", -1) == []


# ---------------------------------------------------------------------------
# R1 - Fronteira entre consoante e vogal (if word[i].lower() not in vogais)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("vogal", ["a", "e", "i", "o", "u"])
def test_r1_vogais_minusculas_nao_contam_como_consoantes(vogal):
    # palavra formada só por uma vogal -> 0 consoantes
    assert select_words(vogal, 0) == [vogal]
    assert select_words(vogal, 1) == []


@pytest.mark.parametrize("vogal", ["A", "E", "I", "O", "U"])
def test_r1_vogais_maiusculas_nao_contam_como_consoantes(vogal):
    assert select_words(vogal, 0) == [vogal]
    assert select_words(vogal, 1) == []


def test_r1_consoante_minuscula_conta():
    assert select_words("b", 1) == ["b"]


def test_r1_consoante_maiuscula_conta():
    assert select_words("B", 1) == ["B"]


def test_r1_letra_y_conta_como_consoante():
    # 'y' não está na lista de vogais
    assert select_words("y", 1) == ["y"]


def test_r1_mistura_maiusculas_e_minusculas_nas_vogais():
    # "AeIoU" -> todas vogais -> 0 consoantes
    assert select_words("AeIoU", 0) == ["AeIoU"]


# ---------------------------------------------------------------------------
# R1 - Preservação de ordem e de palavras originais (sem normalização)
# ---------------------------------------------------------------------------

def test_r1_preserva_ordem_de_aparicao():
    assert select_words("Mary lamb little", 3) == ["Mary", "lamb"]


def test_r1_retorna_palavra_original_com_capitalizacao():
    assert select_words("MARY", 3) == ["MARY"]


def test_r1_palavras_duplicadas_sao_todas_retornadas():
    assert select_words("bcd bcd", 3) == ["bcd", "bcd"]


# ---------------------------------------------------------------------------
# R1 - Tratamento de espaços múltiplos e nas bordas (split())
# ---------------------------------------------------------------------------

def test_r1_espacos_multiplos_entre_palavras_ignorados():
    assert select_words("bcd    fgh", 3) == ["bcd", "fgh"]


def test_r1_espacos_nas_bordas_ignorados():
    assert select_words("   bcd   ", 3) == ["bcd"]


# ---------------------------------------------------------------------------
# R1 - Uma única palavra
# ---------------------------------------------------------------------------

def test_r1_palavra_unica_que_satisfaz():
    assert select_words("little", 4) == ["little"]


def test_r1_palavra_unica_que_nao_satisfaz():
    assert select_words("little", 3) == []


# ---------------------------------------------------------------------------
# R1 - Tipos de entrada inválidos (comportamento atual: exceção)
# ---------------------------------------------------------------------------

def test_r1_s_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        select_words(None, 1)


def test_r1_s_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        select_words(123, 1)


def test_r1_n_none_nao_seleciona_nada_sem_erro():
    # comparação int == None é False; nenhuma palavra é retornada
    assert select_words("bcd", None) == []


def test_r1_n_string_nao_seleciona_nada_sem_erro():
    assert select_words("bcd", "3") == []
