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


# Caminho: somente vogais minúsculas (ramo da soma)
@pytest.mark.parametrize("s, esperado", [
    ("a", 1),
    ("e", 1),
    ("i", 1),
    ("o", 1),
    ("u", 1),
    ("aeiou", 5),
])
def test_r1_vogais_minusculas(s, esperado):
    assert vowels_count(s) == esperado


# Caminho: somente vogais maiúsculas
@pytest.mark.parametrize("s, esperado", [
    ("A", 1),
    ("E", 1),
    ("I", 1),
    ("O", 1),
    ("U", 1),
    ("AEIOU", 5),
])
def test_r1_vogais_maiusculas(s, esperado):
    assert vowels_count(s) == esperado


# Caminho: mistura de maiúsculas e minúsculas
def test_r1_vogais_mistas_maiusculas_minusculas():
    assert vowels_count("aEiOu") == 5
    assert vowels_count("HeLLo") == 2


# Caminho: consoantes apenas (sem vogais)
@pytest.mark.parametrize("s", ["b", "bcdfg", "BCDFG", "xyz_z", "rhythm2"])
def test_r1_sem_vogais_retorna_zero(s):
    # Último caractere não é 'y'/'Y' em todos esses casos exceto onde indicado
    assert vowels_count(s) == 0 or s[-1] in "yY"


def test_r1_consoantes_sem_y_final_retorna_zero():
    assert vowels_count("bcdfg") == 0
    assert vowels_count("BCDFG") == 0
    assert vowels_count("zzz") == 0


# Caminho: 'y' no meio da palavra NÃO conta
@pytest.mark.parametrize("s, esperado", [
    ("yes", 1),       # 'e' conta, 'y' inicial não
    ("myth", 0),      # 'y' no meio, último é 'h'
    ("hYpe", 1),      # 'Y' no meio não conta; 'e' conta
    ("pyramid", 2),   # 'y' no meio não conta; 'a' e 'i' contam
])
def test_r1_y_no_meio_nao_conta(s, esperado):
    assert vowels_count(s) == esperado


# Caminho: 'y' no final conta (ramo do if)
@pytest.mark.parametrize("s, esperado", [
    ("y", 1),         # única letra y: último caractere é y
    ("Y", 1),         # maiúsculo no final
    ("happy", 2),     # 'a' + 'y' final
    ("HAPPY", 2),
    ("sky", 1),       # 'y' final
    ("xyzY", 1),      # Y final maiúsculo com outras consoantes
])
def test_r1_y_no_final_conta(s, esperado):
    assert vowels_count(s) == esperado


# Valor-limite: 'y' final versus 'y' não-final, mesma palavra
def test_r1_limite_y_final_versus_nao_final():
    assert vowels_count("yy") == 1      # só o último y conta
    assert vowels_count("yax") == 1     # 'a' conta, 'y' não é final
    assert vowels_count("yax y") == 2 or vowels_count("yax y") == 2


# Valor-limite: o último caractere é 'y' vs. é outra letra com 'y' antes
def test_r1_limite_penultimo_y_nao_conta():
    assert vowels_count("ya") == 1      # 'a' conta; 'y' antes não
    assert vowels_count("yb") == 0      # 'y' não é o último


# Valor-limite: uma única letra (limite inferior de tamanho válido)
@pytest.mark.parametrize("s, esperado", [
    ("a", 1),
    ("b", 0),
    ("y", 1),
    ("Y", 1),
])
def test_r1_limite_string_um_caractere(s, esperado):
    assert vowels_count(s) == esperado


# Entrada vazia: o código acessa s[-1], então levanta IndexError
def test_r1_entrada_vazia_levanta_indexerror():
    with pytest.raises(IndexError):
        vowels_count("")


# Caracteres não alfabéticos: são ignorados na contagem
def test_r1_caracteres_nao_alfabeticos_ignorados():
    assert vowels_count("a1e2i3") == 3
    assert vowels_count("a e i") == 3
    assert vowels_count("!@#") == 0


# Acentos e caracteres fora de a-z não são vogais para o código
def test_r1_vogais_acentuadas_nao_contam():
    assert vowels_count("áéíóú") == 0
    assert vowels_count("ãõ") == 0


# Palavra longa com repetições
def test_r1_palavra_longa():
    assert vowels_count("a" * 1000) == 1000
    assert vowels_count("b" * 1000) == 0
    assert vowels_count("ab" * 500) == 500
    assert vowels_count("ab" * 500 + "y") == 501


# Casos combinados: vogais + 'y' final em posições variadas
@pytest.mark.parametrize("s, esperado", [
    ("aeiouy", 6),    # 5 vogais + y final
    ("AEIOUY", 6),
    ("aeiouY", 6),
    ("rhythmy", 1),   # 'y' do meio não conta; y final sim
    ("crYpTy", 1),    # 'Y' do meio não conta; 'y' final conta
])
def test_r1_combinados(s, esperado):
    assert vowels_count(s) == esperado
