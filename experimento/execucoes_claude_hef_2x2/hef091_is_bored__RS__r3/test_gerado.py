import pytest
from alvo import is_bored


# R1 — Contagem de "tédios": sentenças que começam com a palavra "I",
# delimitadas por '.', '?' ou '!'.

# --- Exemplos da docstring ---

def test_r1_exemplo_docstring_sem_tedio():
    assert is_bored("Hello world") == 0


def test_r1_exemplo_docstring_com_um_tedio():
    assert is_bored("The sky is blue. The sun is shining. I love this weather") == 1


# --- Caminho: string vazia e sem delimitadores ---

def test_r1_string_vazia_retorna_zero():
    assert is_bored("") == 0


def test_r1_apenas_espacos_retorna_zero():
    assert is_bored("   ") == 0


def test_r1_sem_delimitadores_comecando_com_I_conta_um():
    # Uma única sentença (sem delimitador) que começa com "I "
    assert is_bored("I love python") == 1


def test_r1_sem_delimitadores_nao_comecando_com_I_retorna_zero():
    assert is_bored("love python") == 0


# --- Comparação sentence[0:2] == 'I ' : fronteiras do caractere 'I' e do espaço ---

def test_r1_I_seguido_de_espaco_conta():
    assert is_bored("I am here.") == 1


def test_r1_I_sem_espaco_nao_conta():
    # "It" -> sentence[0:2] == "It" != "I "
    assert is_bored("It is here.") == 0


def test_r1_I_no_fim_da_string_sem_espaco_nao_conta():
    # "I" isolado: sentence[0:2] == "I" != "I "
    assert is_bored("I") == 0


def test_r1_I_com_espaco_no_fim_da_string_conta():
    # "I " exatamente: sentence[0:2] == "I "
    assert is_bored("I ") == 1


def test_r1_minusculo_i_nao_conta():
    assert is_bored("i am here.") == 0


def test_r1_I_no_meio_da_sentenca_nao_conta():
    assert is_bored("Today I went out.") == 0


# --- Delimitadores: '.', '?', '!' e ausência de espaço após eles ---

def test_r1_delimitador_ponto_separa_sentencas():
    assert is_bored("Hi. I am bored.") == 1


def test_r1_delimitador_interrogacao_separa_sentencas():
    assert is_bored("Are you ok? I am bored.") == 1


def test_r1_delimitador_exclamacao_separa_sentencas():
    assert is_bored("Stop! I am bored.") == 1


def test_r1_delimitadores_sem_espaco_seguinte():
    # re.split(r'[.?!]\s*') consome zero espaços também
    assert is_bored("Hi.I am bored") == 1


def test_r1_delimitadores_com_multiplos_espacos_seguintes():
    assert is_bored("Hi.    I am bored") == 1


def test_r1_delimitadores_com_quebra_de_linha_seguinte():
    # \s inclui '\n'
    assert is_bored("Hi.\nI am bored") == 1


def test_r1_virgula_nao_delimita_sentenca():
    # Vírgula não é delimitador: "I" após vírgula não inicia sentença
    assert is_bored("Hello, I am bored") == 0


def test_r1_I_logo_apos_delimitador_sem_espaco_conta():
    assert is_bored("Yes!I am") == 1


# --- Múltiplos tédios e combinação de delimitadores ---

def test_r1_multiplos_tedios_sao_contados():
    assert is_bored("I am bored. I am tired! I want to sleep? I am done.") == 4


def test_r1_mistura_de_delimitadores_e_nao_tedios():
    assert is_bored("I am. You are! We are? I am.") == 2


def test_r1_delimitadores_consecutivos_geram_sentencas_vazias_sem_erro():
    # Sentença vazia: sentence[0:2] == '' != 'I ', não deve contar nem falhar
    assert is_bored("...") == 0


def test_r1_delimitadores_consecutivos_com_tedio():
    assert is_bored("Hi!! I am bored") == 1


def test_r1_tedio_apos_delimitadores_sequenciais_com_espacos():
    assert is_bored("Hi. . . I am bored.") == 1


def test_r1_sentenca_termina_em_delimitador_no_final_sem_sentenca_seguinte():
    assert is_bored("I am bored.") == 1


# --- Entradas inválidas (comportamento atual: tipos não-string) ---

def test_r1_entrada_none_levanta_erro():
    with pytest.raises(TypeError):
        is_bored(None)


def test_r1_entrada_inteiro_levanta_erro():
    with pytest.raises(TypeError):
        is_bored(123)


def test_r1_entrada_lista_levanta_erro():
    with pytest.raises(TypeError):
        is_bored(["I am bored."])
