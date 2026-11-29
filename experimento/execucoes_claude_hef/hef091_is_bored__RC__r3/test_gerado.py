import pytest
from alvo import is_bored


# ---------------------------------------------------------------------------
# R1 — Contagem de "boredoms": sentenças que começam com a palavra "I"
# (seguida de espaço), delimitadas por '.', '?' ou '!'.
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_docstring_exemplo_sem_tedio():
    assert is_bored("Hello world") == 0


def test_r1_docstring_exemplo_com_um_tedio():
    assert is_bored("The sky is blue. The sun is shining. I love this weather") == 1


# Caminho: string vazia (split retorna ['']; sentence[0:2] == '' != 'I ')
def test_r1_string_vazia_retorna_zero():
    assert is_bored("") == 0


# Caminho: apenas espaços
def test_r1_apenas_espacos_retorna_zero():
    assert is_bored("   ") == 0


# Caminho: sentença que começa exatamente com "I " no início da string
def test_r1_I_no_inicio_da_string_conta():
    assert is_bored("I am bored") == 1


# Valor-limite: "I" sem espaço depois não conta (sentence[0:2] == "I" != "I ")
def test_r1_I_sem_espaco_nao_conta():
    assert is_bored("I") == 0


def test_r1_I_seguido_de_ponto_nao_conta():
    assert is_bored("I.") == 0


def test_r1_I_no_fim_sem_espaco_nao_conta():
    # "Ia" começa com "I" mas o segundo caractere não é espaço
    assert is_bored("Ia bored") == 0


# Valor-limite: "I" seguido de espaço conta; "I" seguido de outro caractere não
def test_r1_I_seguido_de_tab_nao_conta():
    assert is_bored("I\tbored") == 0


def test_r1_I_seguido_de_newline_nao_conta():
    assert is_bored("I\nbored") == 0


# Caso sensível a maiúsculas: "i " minúsculo não conta
def test_r1_i_minusculo_nao_conta():
    assert is_bored("i am bored") == 0


# Caso sensível a maiúsculas: "I" precedido de outra palavra não conta
def test_r1_I_no_meio_de_sentenca_nao_conta():
    assert is_bored("Yes I am bored") == 0


# Delimitador '.' : cada sentença que inicia com "I " conta
def test_r1_delimitador_ponto_separa_sentencas():
    assert is_bored("I am tired. I want to sleep. I am done.") == 3


# Delimitador '?'
def test_r1_delimitador_interrogacao_separa_sentencas():
    assert is_bored("Are you ok? I am bored? I think so") == 2


# Delimitador '!'


# Mistura de delimitadores
def test_r1_mistura_de_delimitadores():
    assert is_bored("I one. I two? I three! I four") == 4


# Espaço após delimitador: re.split consome \s* após o delimitador


def test_r1_multiplos_espacos_apos_delimitador():
    assert is_bored("Hello.    I am bored") == 1


def test_r1_multiplos_delimitadores_consecutivos():
    # Sentença vazia entre "!!" não começa com "I "
    assert is_bored("I am bored!! I am bored") == 2


def test_r1_delimitador_no_final_nao_gera_contagem_extra():
    assert is_bored("I am bored.") == 1




# Sentenças que começam com "I" mas com outra palavra iniciando por I
def test_r1_palavra_iniciando_com_I_nao_conta():
    assert is_bored("It is raining. Indeed it is. Ice is cold") == 0


# Sentença formada somente por "I " repetido
def test_r1_varias_sentencas_iniciando_com_I():
    assert is_bored("I. I. I. I.") == 0


def test_r1_varias_sentencas_iniciando_com_I_com_espaco():
    assert is_bored("I a. I b. I c.") == 3


# Quebras de linha e tabs no meio da sentença não interferem na contagem inicial
def test_r1_newline_apos_delimitador_conta_como_espaco():
    assert is_bored("Hello.\nI am bored") == 1


def test_r1_tab_apos_delimitador_conta_como_espaco():
    assert is_bored("Hello.\tI am bored") == 1


# Entradas não-string: o código usa re.split, que exige string/bytes
def test_r1_entrada_none_levanta_TypeError():
    with pytest.raises(TypeError):
        is_bored(None)


def test_r1_entrada_inteiro_levanta_TypeError():
    with pytest.raises(TypeError):
        is_bored(123)


def test_r1_entrada_lista_levanta_TypeError():
    with pytest.raises(TypeError):
        is_bored(["I am bored"])


# Bytes não são aceitos com padrão str; re.split levanta TypeError
def test_r1_entrada_bytes_levanta_TypeError():
    with pytest.raises(TypeError):
        is_bored(b"I am bored")


# Retorno é inteiro (soma de booleanos)
def test_r1_retorno_e_inteiro():
    resultado = is_bored("I am bored. I am bored")
    assert isinstance(resultado, int)
    assert resultado == 2
