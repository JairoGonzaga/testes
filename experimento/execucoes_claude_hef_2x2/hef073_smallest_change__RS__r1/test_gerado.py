import pytest
from alvo import smallest_change


# R1 — Número mínimo de trocas para tornar o array palindrômico
# Cada par (arr[i], arr[n-1-i]) com valores diferentes conta 1 troca.


# --- Exemplos da docstring ---

def test_r1_exemplo_docstring_oito_elementos():
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4


def test_r1_exemplo_docstring_sete_elementos_uma_troca():
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1


def test_r1_exemplo_docstring_ja_palindromo():
    assert smallest_change([1, 2, 3, 2, 1]) == 0


# --- Caminho: laço não executa (lista vazia) ---

def test_r1_lista_vazia_retorna_zero():
    assert smallest_change([]) == 0


# --- Caminho: um único elemento (len // 2 == 0, laço não executa) ---

def test_r1_um_elemento_retorna_zero():
    assert smallest_change([7]) == 0


# --- Caminho: dois elementos (len // 2 == 1) ---

def test_r1_dois_elementos_iguais_retorna_zero():
    assert smallest_change([5, 5]) == 0


def test_r1_dois_elementos_diferentes_retorna_um():
    assert smallest_change([5, 6]) == 1


# --- Caminho: if arr[i] != arr[n-i-1] — ramo "igual" (nenhum incremento) ---

def test_r1_todos_iguais_retorna_zero():
    assert smallest_change([4, 4, 4, 4, 4]) == 0


def test_r1_palindromo_par_sem_trocas():
    assert smallest_change([1, 2, 2, 1]) == 0


# --- Caminho: if arr[i] != arr[n-i-1] — ramo "diferente" (incrementa ans) ---

def test_r1_todos_diferentes_par_retorna_metade():
    # 4 elementos, 2 pares, ambos diferentes
    assert smallest_change([1, 2, 3, 4]) == 2


def test_r1_todos_diferentes_impar_retorna_metade_inteira():
    # 5 elementos, len // 2 == 2 pares comparados; elemento central ignorado
    assert smallest_change([1, 2, 9, 3, 4]) == 2


def test_r1_apenas_primeiro_par_diferente():
    # Pares: (1,4) diferente; (2,3) diferente -> 2 ; ajustado: (1,5) diff, (2,2) igual
    assert smallest_change([1, 2, 3, 2, 5]) == 1


def test_r1_apenas_ultimo_par_diferente():
    # Pares: (1,1) igual; (2,9) diferente
    assert smallest_change([1, 2, 3, 9, 1]) == 1


# --- Limites da condição len(arr) // 2 (par vs ímpar) ---

def test_r1_limite_tamanho_par_considera_todos_os_pares():
    # n=6: len//2 == 3 pares
    assert smallest_change([1, 2, 3, 4, 5, 6]) == 3


def test_r1_limite_tamanho_impar_ignora_central():
    # n=7: len//2 == 3 pares; elemento central (índice 3) nunca comparado
    assert smallest_change([1, 2, 3, 100, 3, 2, 9]) == 1


def test_r1_elemento_central_diferente_nao_conta():
    # Mudar apenas o centro não altera o resultado
    assert smallest_change([1, 2, 3, 0, 3, 2, 1]) == 0
    assert smallest_change([1, 2, 3, 99, 3, 2, 1]) == 0


# --- Limites de índice: primeiro e último elemento ---

def test_r1_primeiro_e_ultimo_diferentes():
    assert smallest_change([1, 0, 0, 2]) == 1


def test_r1_primeiro_e_ultimo_iguais_meio_diferente():
    assert smallest_change([3, 1, 2, 3]) == 1


# --- Valores negativos e zero (inteiros) ---

def test_r1_inteiros_negativos_palindromo():
    assert smallest_change([-1, -2, -1]) == 0


def test_r1_inteiros_negativos_com_diferenca():
    assert smallest_change([-1, -2, -3]) == 1


def test_r1_zeros_e_negativos_misturados():
    assert smallest_change([0, -5, 0, 5]) == 1


# --- Repetições e padrões variados ---

def test_r1_contagem_de_pares_com_repeticao():
    # (1,1) igual; (2,2) igual; (3,4) diferente; (5,5) igual -> 1 troca
    assert smallest_change([1, 2, 3, 4, 2, 1]) == 1


def test_r1_maior_entrada_todos_pares_diferentes():
    arr = list(range(10))  # 0..9, todos pares diferentes
    assert smallest_change(arr) == 5


def test_r1_maior_entrada_palindromo_grande():
    arr = list(range(50)) + list(reversed(range(50)))
    assert smallest_change(arr) == 50


# --- Entradas inválidas (comportamento atual: não tratadas explicitamente) ---

def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        smallest_change(None)


def test_r1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        smallest_change(5)


def test_r1_string_compara_caracteres():
    # Strings são sequências indexáveis: o código funciona sobre caracteres
    assert smallest_change("abba") == 0
    assert smallest_change("abca") == 1
