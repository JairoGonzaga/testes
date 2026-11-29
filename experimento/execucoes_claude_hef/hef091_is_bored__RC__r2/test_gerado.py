import pytest
from alvo import is_bored


# R1 — Contagem de "boredoms": sentenças (delimitadas por '.', '?' ou '!')
# que começam com a palavra "I" seguida de espaço.

# --- Exemplos da docstring ---

def test_r1_exemplo_docstring_sem_tedio():
    assert is_bored("Hello world") == 0


def test_r1_exemplo_docstring_com_um_tedio():
    assert is_bored("The sky is blue. The sun is shining. I love this weather") == 1


# --- Caminhos básicos ---

def test_r1_string_vazia_retorna_zero():
    assert is_bored("") == 0


def test_r1_apenas_a_palavra_I_sem_espaco_nao_conta():
    # sentence[0:2] == 'I ' exige espaço após o 'I'
    assert is_bored("I") == 0


def test_r1_I_seguido_de_espaco_no_inicio_conta():
    assert is_bored("I am bored") == 1


def test_r1_I_no_meio_da_sentenca_nao_conta():
    assert is_bored("Yesterday I am bored") == 0


def test_r1_palavra_comecando_com_I_mas_nao_igual_nao_conta():
    # 'It ' começa com 'I' mas sentence[0:2] == 'It' != 'I '
    assert is_bored("It is raining") == 0


def test_r1_minusculo_i_nao_conta():
    assert is_bored("i am bored") == 0


def test_r1_I_sem_espaco_apos_nao_conta_com_pontuacao_colada():
    # 'I.' -> após split, a sentença 'I' não tem espaço
    assert is_bored("I.") == 0


# --- Delimitadores: '.', '?', '!' ---

def test_r1_delimitador_ponto_separa_sentencas():
    assert is_bored("Hello. I am bored") == 1


def test_r1_delimitador_interrogacao_separa_sentencas():
    assert is_bored("Hello? I am bored") == 1


def test_r1_delimitador_exclamacao_separa_sentencas():
    assert is_bored("Hello! I am bored") == 1


def test_r1_delimitador_virgula_nao_separa_sentencas():
    # ',' não é delimitador: 'Hello, I am bored' não começa com 'I '
    assert is_bored("Hello, I am bored") == 0


def test_r1_delimitador_ponto_e_virgula_nao_separa():
    assert is_bored("Hello; I am bored") == 0




def test_r1_delimitador_seguido_de_espacos_multiplos():
    # \s* consome qualquer quantidade de espaços após o delimitador
    assert is_bored("Hello.     I am bored") == 1


def test_r1_delimitador_sem_espaco_depois_ainda_separa():
    assert is_bored("Hello.I am bored") == 1


def test_r1_delimitador_seguido_de_tab_e_newline():
    assert is_bored("Hello.\tI am bored") == 1
    assert is_bored("Hello.\nI am bored") == 1


def test_r1_I_logo_apos_delimitador_sem_espaco_conta():
    assert is_bored("Hello!I am bored") == 1


# --- Contagem múltipla ---

def test_r1_contagem_de_dois_tedios():
    assert is_bored("I am bored. I am tired. The sky is blue") == 2


def test_r1_contagem_de_tres_tedios_misturando_delimitadores():
    assert is_bored("I like it. I hate it? I love it! I") == 3


def test_r1_contagem_com_todas_sentencas_tedio():
    assert is_bored("I a. I b. I c") == 3


def test_r1_contagem_com_nenhum_tedio_em_muitas_sentencas():
    assert is_bored("A. B. C. D. E") == 0


# --- Espaços e bordas ---

def test_r1_espacos_iniciais_antes_do_I_nao_contam():
    # Sentença inicia com espaço: sentence[0:2] == ' I' != 'I '
    assert is_bored("   I am bored") == 0


def test_r1_espacos_iniciais_apos_delimitador_sao_consumidos():
    # \s* após o delimitador consome os espaços, então conta
    assert is_bored("Hello.   I am bored") == 1


def test_r1_string_apenas_espacos_retorna_zero():
    assert is_bored("     ") == 0


def test_r1_apenas_delimitadores_retorna_zero():
    assert is_bored("...!?") == 0


def test_r1_I_com_espaco_final_sem_conteudo_conta():
    # 'I ' tem exatamente dois caracteres, satisfaz sentence[0:2] == 'I '
    assert is_bored("I ") == 1


def test_r1_I_seguido_de_espaco_e_ponto_final():
    assert is_bored("I . Hello") == 1


def test_r1_sentenca_com_I_depois_de_pontuacao_final_sem_texto():
    assert is_bored("Hello. I") == 0


# --- Maiúsculas/minúsculas e caracteres especiais ---

def test_r1_I_seguido_de_outro_caractere_sem_espaco_nao_conta():
    assert is_bored("I'm bored") == 0
    assert is_bored("I-am bored") == 0


def test_r1_palavra_comecando_com_I_maiusculo_mas_acentuada():
    assert is_bored("Ió bored") == 0


def test_r1_I_unicode_fullwidth_nao_conta():
    assert is_bored("Ｉ am bored") == 0


# --- Entradas inválidas ---

def test_r1_entrada_none_levanta_erro():
    with pytest.raises(TypeError):
        is_bored(None)


def test_r1_entrada_inteiro_levanta_erro():
    with pytest.raises(TypeError):
        is_bored(123)


def test_r1_entrada_lista_levanta_erro():
    with pytest.raises(TypeError):
        is_bored(["I am bored"])


def test_r1_entrada_bytes_levanta_erro():
    with pytest.raises(TypeError):
        is_bored(b"I am bored")
