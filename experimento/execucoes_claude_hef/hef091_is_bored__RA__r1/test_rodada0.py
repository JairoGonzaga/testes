import pytest
from alvo import is_bored


# ---------------------------------------------------------------------------
# R1 - Contagem de "tédios": sentenças que começam com a palavra "I"
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_sem_tedio():
    # Exemplo da docstring: nenhuma sentença começa com "I "
    assert is_bored("Hello world") == 0


def test_r1_exemplo_docstring_com_um_tedio():
    # Exemplo da docstring: a última sentença começa com "I "
    assert is_bored("The sky is blue. The sun is shining. I love this weather") == 1


def test_r1_string_vazia_retorna_zero():
    # Caminho: S == "" -> re.split devolve [""], sentence[0:2] == "" != "I "
    assert is_bored("") == 0


def test_r1_apenas_espacos_retorna_zero():
    assert is_bored("   ") == 0


def test_r1_sentenca_unica_comecando_com_i_retorna_um():
    assert is_bored("I am bored") == 1


def test_r1_sentenca_unica_sem_i_inicial_retorna_zero():
    assert is_bored("We are bored") == 0


# ---------------------------------------------------------------------------
# R1 - Delimitadores de sentença: '.', '?' e '!' (e espaços após eles)
# ---------------------------------------------------------------------------

def test_r1_delimitador_ponto_separa_sentencas():
    assert is_bored("Yes. I am bored") == 1


def test_r1_delimitador_interrogacao_separa_sentencas():
    assert is_bored("Really? I am bored") == 1


def test_r1_delimitador_exclamacao_separa_sentencas():
    assert is_bored("Wow! I am bored") == 1


def test_r1_delimitadores_consecutivos_e_com_espaco():
    # re.split com r'[.?!]\s*' consome espaços após o delimitador
    assert is_bored("Wow!  I am bored.  I am sad?I  wait") == 3


def test_r1_delimitador_sem_espaco_depois_ainda_separa():
    assert is_bored("Hi.I am bored") == 1


def test_r1_multiplos_tedios_em_sequencia():
    assert is_bored("I am bored. I am tired! I want to sleep? I stop") == 4


def test_r1_delimitador_no_final_gera_sentenca_vazia_sem_contagem():
    # Sentença final vazia após o ponto não deve contar
    assert is_bored("I am bored.") == 1


def test_r1_somente_delimitadores_retorna_zero():
    assert is_bored("...?!") == 0


# ---------------------------------------------------------------------------
# R1 - Limites da condição sentence[0:2] == 'I ' (comparação de 2 caracteres)
# ---------------------------------------------------------------------------

def test_r1_limite_i_seguido_de_espaco_conta():
    # Exatamente "I " no início -> conta
    assert is_bored("I ") == 1


def test_r1_limite_i_sem_espaco_nao_conta():
    # "I" seguido de letra -> sentence[0:2] == "Ia" != "I "
    assert is_bored("Ia") == 0


def test_r1_limite_i_sozinho_nao_conta():
    # Apenas "I" (1 caractere) -> sentence[0:2] == "I" != "I "
    assert is_bored("I") == 0


def test_r1_limite_i_com_tab_nao_conta():
    # Comparação é estritamente com espaço ' '
    assert is_bored("I\tam bored") == 0


def test_r1_limite_minusculo_i_nao_conta():
    # Comparação é case-sensitive
    assert is_bored("i am bored") == 0


def test_r1_limite_palavra_comecando_com_i_mas_nao_e_a_palavra_i():
    # "It" começa com "I" mas não com "I " -> não conta
    assert is_bored("It is raining") == 0


def test_r1_limite_espaco_inicial_antes_do_i_nao_conta():
    # \s* consome espaços após o delimitador, mas um espaço no início
    # da string (sem delimitador antes) faz sentence começar com " I"
    assert is_bored(" I am bored") == 0


def test_r1_limite_espaco_apos_delimitador_remove_espaco_inicial():
    # Após delimitador, \s* consome o espaço -> "I " no início da sentença
    assert is_bored("Hi. I am bored") == 1


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    # re.split(None) lança TypeError
    with pytest.raises(TypeError):
        is_bored(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        is_bored(123)


def test_r1_entrada_lista_levanta_type_error():
    with pytest.raises(TypeError):
        is_bored(["I am bored"])


def test_r1_entrada_bytes_levanta_type_error():
    # re.split com padrão str sobre bytes lança TypeError
    with pytest.raises(TypeError):
        is_bored(b"I am bored")


# ---------------------------------------------------------------------------
# R1 - Caracteres não ASCII e casos de borda adicionais
# ---------------------------------------------------------------------------

def test_r1_unicode_tedio_com_acento_depois_do_i():
    # "I " continua valendo mesmo com acentos no resto da sentença
    assert is_bored("I amo ação") == 1


def test_r1_unicode_sentenca_comecando_com_letra_acentuada_nao_conta():
    assert is_bored("É tedioso") == 0


def test_r1_string_com_quebras_de_linha_como_separador_nao_divide():
    # Quebra de linha não é delimitador, mas \s* após '.' a consome.
    # Sem delimitador, "\nI am bored" começa com "\n" -> não conta.
    assert is_bored("Hello\nI am bored") == 0
