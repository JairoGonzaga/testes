import pytest
from alvo import is_bored


# ---------------------------------------------------------------------------
# R1 - Contagem de frases que começam com "I " (delimitadas por '.', '?', '!')
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_sem_tedio():
    # Exemplo da docstring: nenhuma frase começa com "I"
    assert is_bored("Hello world") == 0


def test_r1_exemplo_docstring_com_tedio():
    # Exemplo da docstring: uma frase começa com "I"
    assert is_bored("The sky is blue. The sun is shining. I love this weather") == 1


def test_r1_string_vazia_retorna_zero():
    # Caminho: string vazia -> re.split devolve [''] -> sentence[0:2] == '' != 'I '
    assert is_bored("") == 0


def test_r1_apenas_espacos_retorna_zero():
    assert is_bored("   ") == 0


def test_r1_apenas_delimitadores_retorna_zero():
    assert is_bored("...") == 0
    assert is_bored("???") == 0
    assert is_bored("!!!") == 0


# ---------------------------------------------------------------------------
# R1 - Validação de "I " no início da frase (valores-limite de sentence[0:2])
# ---------------------------------------------------------------------------

def test_r1_I_sozinho_sem_espaco_nao_conta():
    # sentence[0:2] == 'I' (len 1) != 'I '
    assert is_bored("I") == 0


def test_r1_I_seguido_de_espaco_no_final_conta():
    # 'I ' exatamente: sentence[0:2] == 'I '
    assert is_bored("I ") == 1


def test_r1_I_seguido_de_palavra_conta():
    assert is_bored("I am here") == 1


def test_r1_I_sem_espaco_colado_em_palavra_nao_conta():
    # 'Iam' -> sentence[0:2] == 'Ia'
    assert is_bored("Iam here") == 0


def test_r1_I_com_tab_nao_conta():
    # 'I\t' -> sentence[0:2] == 'I\t' != 'I '
    assert is_bored("I\there") == 0


def test_r1_I_com_newline_nao_conta():
    assert is_bored("I\nhere") == 0


def test_r1_minuscula_i_nao_conta():
    # comparação é case-sensitive
    assert is_bored("i am here") == 0


def test_r1_palavra_comecando_com_I_mas_nao_I_sozinho():
    # 'In ' -> sentence[0:2] == 'In'
    assert is_bored("In the morning") == 0


def test_r1_I_no_meio_da_frase_nao_conta():
    assert is_bored("Yesterday I went out") == 0


# ---------------------------------------------------------------------------
# R1 - Delimitadores: '.', '?', '!' e separação por re.split(r'[.?!]\s*')
# ---------------------------------------------------------------------------

def test_r1_delimitador_ponto_separa_frases():
    assert is_bored("Hi. I am bored") == 1


def test_r1_delimitador_interrogacao_separa_frases():
    assert is_bored("Hi? I am bored") == 1


def test_r1_delimitador_exclamacao_separa_frases():
    assert is_bored("Hi! I am bored") == 1


def test_r1_delimitador_sem_espaco_depois_ainda_separa():
    # \s* aceita zero espaços
    assert is_bored("Hi.I am bored") == 1


def test_r1_delimitador_com_multiplos_espacos_separa():
    assert is_bored("Hi.    I am bored") == 1


def test_r1_delimitador_com_newline_depois_separa():
    # \s* inclui '\n'
    assert is_bored("Hi.\nI am bored") == 1


def test_r1_virgula_nao_separa_frases():
    # vírgula não é delimitador: "Hi, I am bored" -> uma única frase iniciando com 'Hi'
    assert is_bored("Hi, I am bored") == 0


def test_r1_ponto_virgula_nao_separa_frases():
    assert is_bored("Hi; I am bored") == 0


def test_r1_I_logo_apos_inicio_sem_delimitador_conta():
    # primeira frase começa com 'I '
    assert is_bored("I am bored. Really.") == 1


def test_r1_I_apos_multiplos_delimitadores_mistos():
    # "Hi!? I bored" -> split gera '', 'I bored' (após '!?' consumido pelo regex e \s*)
    assert is_bored("Hi!? I bored") == 1


# ---------------------------------------------------------------------------
# R1 - Contagem agregada (soma de múltiplas frases)
# ---------------------------------------------------------------------------

def test_r1_conta_multiplas_frases_com_I():
    assert is_bored("I am bored. I am tired. I want to sleep!") == 3


def test_r1_conta_apenas_frases_com_I_no_inicio():
    assert is_bored("I am bored. You are not. I agree? We do!") == 2


def test_r1_mistura_de_frases_com_e_sem_I():
    text = "The sky is blue. I love it! Why? I do. Nothing else."
    assert is_bored(text) == 2


def test_r1_frase_final_sem_delimitador_com_I_conta():
    assert is_bored("The sky is blue. I love this weather") == 1


def test_r1_varias_frases_I_consecutivas_sem_espaco_extra():
    assert is_bored("I.I.I.") == 0


def test_r1_varias_frases_I_consecutivas_com_espaco():
    assert is_bored("I. I. I.") == 3


# ---------------------------------------------------------------------------
# R1 - Entradas especiais / não ASCII
# ---------------------------------------------------------------------------

def test_r1_unicode_nao_afeta_contagem():
    assert is_bored("Olá mundo. I am bored. Café?") == 1


def test_r1_string_com_apenas_I_e_delimitadores_com_espaco():
    assert is_bored("I ! I ? I .") == 3


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_none_levanta_TypeError():
    # re.split com None -> TypeError
    with pytest.raises(TypeError):
        is_bored(None)


def test_r1_inteiro_levanta_TypeError():
    with pytest.raises(TypeError):
        is_bored(123)


def test_r1_lista_levanta_TypeError():
    with pytest.raises(TypeError):
        is_bored(["I am bored"])


def test_r1_bytes_levanta_TypeError():
    # re.split com str pattern em bytes -> TypeError
    with pytest.raises(TypeError):
        is_bored(b"I am bored")
