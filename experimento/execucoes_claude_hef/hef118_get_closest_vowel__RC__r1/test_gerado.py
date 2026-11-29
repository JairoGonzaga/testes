import pytest
from alvo import get_closest_vowel


# ---------------------------------------------------------------------------
# R1 — Encontrar a vogal mais próxima, pela direita, que esteja entre duas
#      consoantes. Vogais no início e no fim da palavra não contam.
#      Retorna "" se nenhuma vogal satisfizer a condição.
# ---------------------------------------------------------------------------


# Exemplos explícitos da docstring (R1)

def test_r1_exemplo_yogurt_retorna_u():
    assert get_closest_vowel("yogurt") == "u"


def test_r1_exemplo_full_maiuscula_retorna_U():
    assert get_closest_vowel("FULL") == "U"


def test_r1_exemplo_quick_retorna_vazio():
    assert get_closest_vowel("quick") == ""


def test_r1_exemplo_ab_retorna_vazio():
    assert get_closest_vowel("ab") == ""


# Guarda de tamanho: len(word) < 3 -> ""  (limite inferior e superior)

def test_r1_guarda_tamanho_palavra_vazia_retorna_vazio():
    assert get_closest_vowel("") == ""


def test_r1_guarda_tamanho_uma_letra_consoante_retorna_vazio():
    assert get_closest_vowel("b") == ""


def test_r1_guarda_tamanho_uma_letra_vogal_retorna_vazio():
    assert get_closest_vowel("a") == ""


def test_r1_guarda_tamanho_duas_letras_retorna_vazio():
    assert get_closest_vowel("ba") == ""


def test_r1_guarda_tamanho_exatamente_tres_letras_consoante_vogal_consoante():
    # len == 3 não cai na guarda; i = 1 é avaliado
    assert get_closest_vowel("bab") == "a"


def test_r1_guarda_tamanho_tres_letras_sem_vogal_interna():
    assert get_closest_vowel("bcd") == ""


# Intervalo do laço: range(len-2, 0, -1)
# Posição 0 nunca é avaliada (vogal inicial não conta)
# Posição len-1 nunca é avaliada (vogal final não conta)
# Posição len-2 é a primeira avaliada

def test_r1_vogal_inicial_nao_conta():
    assert get_closest_vowel("abc") == ""


def test_r1_vogal_final_nao_conta():
    assert get_closest_vowel("bca") == ""


def test_r1_vogal_inicial_e_final_ignoradas_com_consoantes_no_meio():
    assert get_closest_vowel("abca") == ""


def test_r1_limite_indice_penultimo_e_avaliado():
    # vogal exatamente em len-2, cercada por consoantes
    assert get_closest_vowel("bcaxd") == "a"


def test_r1_limite_indice_1_e_avaliado():
    # vogal exatamente em índice 1 (menor índice avaliado pelo laço)
    assert get_closest_vowel("bab") == "a"


def test_r1_limite_indice_zero_nao_e_avaliado_mesmo_cercado():
    # índice 0 é vogal e índice 1 é consoante: não há vogal interna válida
    assert get_closest_vowel("ab") == ""


# Ordem de varredura: da direita para a esquerda -> retorna a primeira encontrada

def test_r1_retorna_vogal_mais_a_direita_quando_ha_varias():
    # "yogurt": 'o' (idx 1) e 'u' (idx 3) são candidatas; deve retornar 'u'
    assert get_closest_vowel("yogurt") == "u"


def test_r1_retorna_mais_a_direita_mesmo_que_esquerda_tambem_valida():
    assert get_closest_vowel("bababab") == "a"


def test_r1_ignora_vogal_mais_a_direita_que_nao_e_cercada_e_pega_anterior():
    # 'e' no fim cercada por 'o' à esquerda? 'o' é vogal -> 'e' não vale
    # 'o' (idx 1) cercada por 'b' e 'a'? 'a' é vogal -> não vale
    # resultado esperado: ""
    assert get_closest_vowel("boae") == ""


def test_r1_vogal_direita_invalida_passa_para_vogal_esquerda_valida():
    # "bacade": 'e' final (ignorada); 'd' consoante; 'a' idx 3 cercada por 'c' e 'd' -> 'a'
    assert get_closest_vowel("bacade") == "a"


# Condição de cercamento: word[i-1] e word[i+1] devem ser consoantes

def test_r1_cercamento_vizinho_esquerdo_vogal_rejeita():
    # 'a' (idx 2) tem vizinho esquerdo 'o' vogal -> rejeitada
    assert get_closest_vowel("boabc") == ""


def test_r1_cercamento_vizinho_direito_vogal_rejeita():
    # 'a' (idx 2) tem vizinho direito 'e' vogal -> rejeitada
    assert get_closest_vowel("bbaex") == ""


def test_r1_cercamento_ambos_vizinhos_consoantes_aceita():
    assert get_closest_vowel("xbaby") == "a"


def test_r1_cercamento_vogal_seguida_de_vogal_nao_conta_como_isolada():
    # "quick": 'i' (idx 2) vizinho 'u' vogal -> rejeitada; 'u' idx 1 é avaliada? len=5,
    # range(3,0,-1) -> idx 3 'c', 2 'i' (rejeitada), 1 'u' (vizinhos 'q' e 'i'): 'i' é vogal
    assert get_closest_vowel("quick") == ""


def test_r1_cercamento_vogal_entre_consoantes_com_vogal_adjacente_a_esquerda():
    # "aeb" tamanho 3: idx 1 'e' vizinhos 'a' (vogal) e 'b' -> rejeitada
    assert get_closest_vowel("aeb") == ""


# Vogais maiúsculas e minúsculas (case sensitive) — conjunto de vogais

@pytest.mark.parametrize("vogal", ["a", "e", "i", "o", "u"])
def test_r1_vogais_minusculas_reconhecidas(vogal):
    palavra = "b" + vogal + "b"
    assert get_closest_vowel(palavra) == vogal


@pytest.mark.parametrize("vogal", ["A", "E", "I", "O", "U"])
def test_r1_vogais_maiusculas_reconhecidas(vogal):
    palavra = "B" + vogal + "B"
    assert get_closest_vowel(palavra) == vogal


def test_r1_case_sensitive_vogal_maiuscula_com_consoante_minuscula_e_reconhecida():
    # 'A' está no conjunto de vogais e é cercada por consoantes
    assert get_closest_vowel("bAb") == "A"


def test_r1_case_sensitive_vogal_minuscula_entre_maiusculas_consoantes():
    assert get_closest_vowel("BaB") == "a"


def test_r1_case_sensitive_full_retorna_maiuscula():
    assert get_closest_vowel("FULL") == "U"


def test_r1_case_sensitive_mistura_retorna_vogal_original():
    # 'U' maiúscula cercada por consoantes minúsculas
    assert get_closest_vowel("xUx") == "U"


def test_r1_vogal_y_nao_e_vogal():
    # 'y' não está no conjunto de vogais
    assert get_closest_vowel("byb") == ""


def test_r1_consoante_maiuscula_nao_e_vogal():
    assert get_closest_vowel("BCD") == ""


# Conjunto de vogais: 'O' e 'U' e 'I' estão no set; 'E' também. Verifica 'E' e 'I'
# separadamente pela ordem de declaração do set (ambas presentes)

def test_r1_vogal_E_maiuscula_reconhecida():
    assert get_closest_vowel("BEB") == "E"


def test_r1_vogal_I_maiuscula_reconhecida():
    assert get_closest_vowel("BIB") == "I"


def test_r1_vogal_O_maiuscula_reconhecida():
    assert get_closest_vowel("BOB") == "O"


def test_r1_vogal_U_maiuscula_reconhecida():
    assert get_closest_vowel("BUB") == "U"


def test_r1_vogal_A_maiuscula_reconhecida():
    assert get_closest_vowel("BAB") == "A"


# Retorno vazio quando nenhuma vogal satisfaz a condição

def test_r1_sem_vogais_retorna_vazio():
    assert get_closest_vowel("bcdfg") == ""


def test_r1_somente_vogais_retorna_vazio():
    assert get_closest_vowel("aeiou") == ""


def test_r1_vogais_consecutivas_retorna_vazio():
    assert get_closest_vowel("bbaaebb") == ""


def test_r1_todas_vogais_sem_cercamento_valido_retorna_vazio():
    assert get_closest_vowel("aeiouAEIOU") == ""


# Casos de palavras longas e combinações



def test_r1_palavra_com_multiplas_vogais_validas_retorna_a_mais_direita():
    # "bababa": idx 4 'b'? índices: b0 a1 b2 a3 b4 a5; len=6, range(4,0,-1)
    # idx 4 'b' não é vogal; idx 3 'a' cercada por 'b' e 'b' -> 'a'
    assert get_closest_vowel("bababa") == "a"


def test_r1_palavra_com_vogal_valida_apenas_no_meio():
    assert get_closest_vowel("xxxOxxx") == "O"


def test_r1_retorno_e_caractere_unico():
    resultado = get_closest_vowel("yogurt")
    assert isinstance(resultado, str)
    assert len(resultado) == 1
