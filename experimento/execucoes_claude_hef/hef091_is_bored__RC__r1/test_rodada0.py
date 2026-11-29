import pytest
from alvo import is_bored


# ---------------------------------------------------------------------------
# R1 — Contagem de "boredoms": sentenças que começam com a palavra "I"
# (seguida de espaço), delimitadas por '.', '?' ou '!'.
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_docstring_sem_tedio():
    assert is_bored("Hello world") == 0


def test_r1_exemplo_docstring_um_tedio():
    assert is_bored("The sky is blue. The sun is shining. I love this weather") == 1


# Caminho: string vazia (split retorna ['']; sentence[0:2] == '' != 'I ')
def test_r1_string_vazia_retorna_zero():
    assert is_bored("") == 0


# Caminho: apenas espaços
def test_r1_somente_espacos_retorna_zero():
    assert is_bored("   ") == 0


# Caminho: sentença começando com "I " sem delimitador final
def test_r1_i_no_inicio_sem_delimitador_conta_um():
    assert is_bored("I am bored") == 1


# Caminho: "I" seguido de espaço como única palavra de sentença
def test_r1_somente_i_com_espaco_depois_do_delimitador_conta():
    assert is_bored("I ") == 1


# Caminho: "I" sem espaço depois (ex.: "It") não conta
def test_r1_palavra_comecando_com_i_sem_espaco_nao_conta():
    assert is_bored("It is raining.") == 0


# Caminho: apenas a letra "I" sem espaço (sentence[0:2] == 'I' != 'I ')
def test_r1_somente_letra_i_sem_espaco_nao_conta():
    assert is_bored("I") == 0


# Caminho: minúscula "i " não conta (comparação é case-sensitive)
def test_r1_i_minusculo_nao_conta():
    assert is_bored("i am bored.") == 0


# Caminho: "I" no meio da sentença não conta
def test_r1_i_no_meio_da_sentenca_nao_conta():
    assert is_bored("Today I am bored.") == 0


# Limite: delimitador '.' seguido de "I " conta
def test_r1_delimitador_ponto_separa_sentenca_conta():
    assert is_bored("Yes.I am bored") == 1


# Limite: delimitador '?' seguido de "I " conta
def test_r1_delimitador_interrogacao_separa_sentenca_conta():
    assert is_bored("Are you there? I am bored") == 1


# Limite: delimitador '!' seguido de "I " conta
def test_r1_delimitador_exclamacao_separa_sentenca_conta():
    assert is_bored("Stop it! I am bored") == 1


# Limite: vários delimitadores diferentes, todos com "I " após
def test_r1_todos_os_delimitadores_contam_separadamente():
    assert is_bored("I a. I b? I c!") == 3


# Limite: delimitador seguido de múltiplos espaços (\s*) ainda separa
def test_r1_delimitador_com_varios_espacos_depois_conta():
    assert is_bored("Done.     I am bored") == 1


# Limite: delimitador seguido de tab/newline (\s inclui whitespace)
def test_r1_delimitador_com_tab_e_newline_depois_conta():
    assert is_bored("Done.\t\nI am bored") == 1


# Limite: sem espaço após delimitador ainda separa (\s* aceita zero)
def test_r1_delimitador_sem_espaco_depois_separa():
    assert is_bored("Hello.I am here.I bored") == 2


# Caminho: múltiplos tédios em sequência
def test_r1_multiplos_tedios_sao_contados():
    texto = "I am bored. Nothing here. I am tired! I want to sleep? I"
    assert is_bored(texto) == 3


# Caminho: delimitador final sem sentença seguinte não gera contagem extra
def test_r1_delimitador_final_nao_gera_sentenca_extra():
    assert is_bored("I am bored.") == 1


# Caminho: sentenças vazias entre delimitadores consecutivos
def test_r1_delimitadores_consecutivos_geram_sentencas_vazias_sem_contagem():
    assert is_bored("...") == 0
    assert is_bored("?!.") == 0


# Caminho: "I" seguido de delimitador não conta (sentence[0:2] == 'I.' != 'I ')
def test_r1_i_seguido_de_delimitador_nao_conta():
    assert is_bored("I. Hello") == 0


# Caminho: "I" seguido de outro caractere de pontuação não conta
def test_r1_i_seguido_de_virgula_nao_conta():
    assert is_bored("I, am bored") == 0


# Caminho: "I" seguido de tab não conta (apenas espaço literal ' ' conta)
def test_r1_i_seguido_de_tab_nao_conta():
    assert is_bored("I\tam bored") == 0


# Caminho: "I" seguido de newline não conta
def test_r1_i_seguido_de_newline_nao_conta():
    assert is_bored("I\nam bored") == 0


# Caminho: "I" como palavra isolada após delimitador conta somente se houver espaço
def test_r1_i_isolado_apos_delimitador_com_espaco_conta():
    assert is_bored("Hi. I ") == 1


# Caminho: entrada com apenas delimitadores e espaços
def test_r1_somente_delimitadores_e_espacos_retorna_zero():
    assert is_bored(" . ? ! ") == 0


# Caminho: contagem não é afetada por "I" dentro de outra palavra
def test_r1_palavras_contendo_i_nao_contam():
    assert is_bored("Ice is cold. Idea is good.") == 0


# Caminho: início da string com "I " conta mesmo sem delimitador antes
def test_r1_primeira_sentenca_comecando_com_i_conta():
    assert is_bored("I want. Hello. I need") == 2


# Caminho: texto longo com mistura de casos
def test_r1_texto_misto_longo():
    texto = (
        "The weather is nice today. I went outside! Did you? "
        "I think so. He said I could go. Idle hands? I am bored!"
    )
    assert is_bored(texto) == 3


# Entradas inválidas: None levanta TypeError (re.split exige str)
def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        is_bored(None)


# Entradas inválidas: não-string (int) levanta TypeError
def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        is_bored(123)


# Entradas inválidas: lista levanta TypeError
def test_r1_entrada_lista_levanta_type_error():
    with pytest.raises(TypeError):
        is_bored(["I am bored"])


# Tipo de retorno: sempre int
def test_r1_retorno_e_inteiro():
    assert isinstance(is_bored("I am bored. I am bored."), int)
    assert isinstance(is_bored(""), int)
