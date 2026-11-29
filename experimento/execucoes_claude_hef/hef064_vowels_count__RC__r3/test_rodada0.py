import pytest
from alvo import vowels_count


# ---------------------------------------------------------------------------
# R1 — Contagem de vogais (a, e, i, o, u, maiúsculas ou minúsculas)
# e 'y'/'Y' conta como vogal somente quando é o último caractere.
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_docstring_abcde():
    assert vowels_count("abcde") == 2


def test_r1_exemplo_docstring_acedy():
    assert vowels_count("ACEDY") == 3


# Caminho: somente vogais minúsculas, sem 'y' final
@pytest.mark.parametrize(
    "word, expected",
    [
        ("a", 1),
        ("e", 1),
        ("i", 1),
        ("o", 1),
        ("u", 1),
        ("aeiou", 5),
        ("bcdfg", 0),
        ("hello", 2),
        ("programa", 3),
    ],
)
def test_r1_vogais_minusculas(word, expected):
    assert vowels_count(word) == expected


# Caminho: somente vogais maiúsculas, sem 'Y' final
@pytest.mark.parametrize(
    "word, expected",
    [
        ("A", 1),
        ("E", 1),
        ("I", 1),
        ("O", 1),
        ("U", 1),
        ("AEIOU", 5),
        ("BCDFG", 0),
        ("HELLO", 2),
    ],
)
def test_r1_vogais_maiusculas(word, expected):
    assert vowels_count(word) == expected


# Caminho: mistura de maiúsculas e minúsculas


# Caminho: 'y' no meio da palavra NÃO conta (ramo do if falso, sem final y)
@pytest.mark.parametrize(
    "word, expected",
    [
        ("yellow", 2),   # 'y' inicial e 'y' no meio não contam; 'e','o' contam
        ("myth", 0),     # 'y' no meio não conta
        ("sky_a", 1),    # último caractere é 'a', 'y' interno não conta
        ("ayb", 1),      # 'y' no meio não conta
    ],
)
def test_r1_y_no_meio_nao_conta(word, expected):
    assert vowels_count(word) == expected


# Caminho: 'y' final minúsculo conta (ramo s[-1] == 'y' verdadeiro)
@pytest.mark.parametrize(
    "word, expected",
    [
        ("y", 1),        # único caractere 'y' — é o último
        ("by", 1),
        ("sky", 1),
        ("pretty", 2),   # 'e' + 'y' final
        ("happy", 2),    # 'a' + 'y' final
    ],
)
def test_r1_y_final_minusculo_conta(word, expected):
    assert vowels_count(word) == expected


# Caminho: 'Y' final maiúsculo conta (ramo s[-1] == 'Y' verdadeiro)
@pytest.mark.parametrize(
    "word, expected",
    [
        ("Y", 1),
        ("BY", 1),
        ("SKY", 1),
        ("PRETTY", 2),
        ("ACEDY", 3),
    ],
)
def test_r1_y_final_maiusculo_conta(word, expected):
    assert vowels_count(word) == expected


# Limite: 'y' final em palavra com 'y' também no meio
def test_r1_y_final_e_y_no_meio():
    # 'y' no meio não conta, 'y' final conta
    assert vowels_count("yay") == 2  # 'a' + 'y' final
    assert vowels_count("YyY") == 1  # apenas o 'Y' final


# Limite: caractere final que NÃO é 'y'/'Y' (ramo do if falso)
@pytest.mark.parametrize(
    "word, expected",
    [
        ("ya", 1),   # último é 'a'
        ("yz", 0),   # último é 'z'
        ("Yz", 0),   # último é 'z'
    ],
)
def test_r1_ultimo_caractere_nao_y(word, expected):
    assert vowels_count(word) == expected


# Limite: palavra sem vogais e sem 'y' final


# Caminho: string de um único caractere não vogal
@pytest.mark.parametrize("word", ["b", "z", "B", "Z", "1", " ", "!"])
def test_r1_unico_caractere_nao_vogal(word):
    assert vowels_count(word) == 0


# Caminho: caracteres não alfabéticos misturados
def test_r1_caracteres_nao_alfabeticos():
    assert vowels_count("a1e2i3o!u") == 5
    assert vowels_count("123") == 0
    assert vowels_count("a b c") == 1


# Caminho: palavra longa
def test_r1_palavra_longa():
    word = "aeiou" * 100
    assert vowels_count(word) == 500


# Caminho: palavra longa terminando em 'y'
def test_r1_palavra_longa_terminando_em_y():
    word = "b" * 50 + "a" * 10 + "y"
    assert vowels_count(word) == 11


# Entrada inválida: string vazia
# O código acessa s[-1] sem verificação, então levanta IndexError.
def test_r1_string_vazia_levanta_indexerror():
    with pytest.raises(IndexError):
        vowels_count("")


# Entrada inválida: tipo não string
# O código percorre o objeto e acessa s[-1]; para inteiros levanta TypeError.
def test_r1_entrada_nao_string_levanta_erro():
    with pytest.raises(TypeError):
        vowels_count(123)
    with pytest.raises(TypeError):
        vowels_count(None)


# Caso de limite: string com espaços finais (último caractere é espaço)
def test_r1_espaco_final_nao_conta_y():
    assert vowels_count("sky ") == 0  # último é espaço, 'y' não é final
