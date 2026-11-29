import pytest
from alvo import get_closest_vowel


# ---------------------------------------------------------------------------
# R1 — Encontrar a vogal mais próxima da direita, entre duas consoantes,
#      ignorando vogais no início e no fim da palavra. Retornar "" se não
#      houver tal vogal. Sensível a maiúsculas/minúsculas.
# ---------------------------------------------------------------------------

# Exemplos da docstring (R1)

def test_r1_exemplo_yogurt_retorna_u():
    assert get_closest_vowel("yogurt") == "u"


def test_r1_exemplo_full_maiuscula_retorna_U():
    assert get_closest_vowel("FULL") == "U"


def test_r1_exemplo_quick_retorna_vazio():
    assert get_closest_vowel("quick") == ""


def test_r1_exemplo_ab_retorna_vazio():
    assert get_closest_vowel("ab") == ""


# Guarda de tamanho: len(word) < 3 -> ""  (limite inferior e superior)

def test_r1_guarda_tamanho_string_vazia_retorna_vazio():
    assert get_closest_vowel("") == ""


def test_r1_guarda_tamanho_um_caractere_consoante_retorna_vazio():
    assert get_closest_vowel("b") == ""


def test_r1_guarda_tamanho_um_caractere_vogal_retorna_vazio():
    assert get_closest_vowel("a") == ""


def test_r1_guarda_tamanho_dois_caracteres_retorna_vazio():
    assert get_closest_vowel("ba") == ""


def test_r1_limite_tamanho_tres_caracteres_consoante_vogal_consoante():
    # len == 3 é o primeiro tamanho que passa pela guarda
    assert get_closest_vowel("bab") == "a"


def test_r1_limite_tamanho_tres_caracteres_nao_vogal_no_meio():
    assert get_closest_vowel("bbb") == ""


def test_r1_limite_tamanho_tres_caracteres_vogal_nas_pontas_nao_conta():
    # Vogais no início e no fim não contam
    assert get_closest_vowel("aba") == ""


# Vogais no início e no fim não contam (range termina em 1, começa em len-2)

def test_r1_vogal_inicial_nao_conta():
    assert get_closest_vowel("abcd") == ""


def test_r1_vogal_final_nao_conta():
    assert get_closest_vowel("dcba") == ""


def test_r1_vogal_no_indice_zero_ignorada_mesmo_com_consoantes_depois():
    assert get_closest_vowel("aBcDe") == ""


def test_r1_vogal_no_penultimo_indice_com_consoante_final_e_antes_consoante():
    # word[len-2] é alcançado pelo range (primeiro índice testado)
    assert get_closest_vowel("bbaB") == "a"


def test_r1_vogal_no_indice_um_e_consoantes_vizinhas():
    # índice 1 é o menor índice avaliado pelo range (limite inferior)
    assert get_closest_vowel("bab") == "a"


def test_r1_vogal_no_indice_zero_nao_avaliada_mesmo_com_condicoes_validas():
    # índice 0 nunca é avaliado (range para em 1, exclusivo)
    assert get_closest_vowel("abb") == ""


def test_r1_vogal_no_ultimo_indice_nao_avaliada():
    # último índice nunca é avaliado (range começa em len-2)
    assert get_closest_vowel("bba") == ""


# Varredura da direita para a esquerda: retorna a PRIMEIRA ocorrência
# encontrada a partir da direita (mais próxima do fim).

def test_r1_retorna_vogal_mais_a_direita_quando_ha_varias_candidatas():
    # "abacad": candidatos 'a' em 1 (vizinhos b,b? não) ... testa a mais à direita
    assert get_closest_vowel("bacadb") == "a"


def test_r1_retorna_vogal_mais_a_direita_entre_duas_validas():
    # Duas vogais válidas: 'e' (índice 2) e 'o' (índice 4); retorna 'o'
    assert get_closest_vowel("bebobb") == "o"


def test_r1_retorna_primeira_valida_da_direita_nao_da_esquerda():
    assert get_closest_vowel("xaxexbb") == "e"


# Condições de vizinhança: ambos os vizinhos devem ser consoantes

def test_r1_vizinho_esquerdo_vogal_invalida():
    # 'a' em 'eab' tem vizinho esquerdo 'e' (vogal) -> não conta
    assert get_closest_vowel("beab") == ""


def test_r1_vizinho_direito_vogal_invalida():
    # 'a' em 'bae' tem vizinho direito 'e' (vogal) -> não conta
    assert get_closest_vowel("bbaeb") == ""


def test_r1_ambos_vizinhos_vogais_invalida():
    assert get_closest_vowel("bbeaei") == ""


def test_r1_vizinho_esquerdo_consoante_vizinho_direito_consoante_valida():
    assert get_closest_vowel("bbab") == "a"




def test_r1_vogal_invalida_dá_lugar_a_vogal_valida_mais_a_esquerda():
    # 'o' em "bobeb" é inválida (vizinho 'e'); 'o' em índice 1 é válido
    assert get_closest_vowel("bobeb") == "e"


def test_r1_consoantes_consecutivas_sem_vogal_retorna_vazio():
    assert get_closest_vowel("bcdfg") == ""


# Sensibilidade a maiúsculas/minúsculas (case sensitive)

def test_r1_vogal_minuscula_retorna_minuscula():
    assert get_closest_vowel("bbab") == "a"


def test_r1_vogal_maiuscula_retorna_maiuscula():
    assert get_closest_vowel("BBAB") == "A"


def test_r1_vogal_maiuscula_E_retorna_E():
    assert get_closest_vowel("bbEb") == "E"


def test_r1_vogal_maiuscula_I_retorna_I():
    assert get_closest_vowel("bbIb") == "I"


def test_r1_vogal_maiuscula_O_retorna_O():
    assert get_closest_vowel("bbOb") == "O"


def test_r1_vogal_maiuscula_U_retorna_U():
    assert get_closest_vowel("BBUB") == "U"


def test_r1_mistura_maiuscula_minuscula_vizinhos_vogais_maiusculas_invalida():
    # 'A' com vizinho 'E' (vogal, maiúscula) -> inválido
    assert get_closest_vowel("bbAEb") == ""


def test_r1_mistura_caso_vizinhos_consoantes_maiusculas_valida():
    assert get_closest_vowel("BCaDE") == "a"


def test_r1_vizinho_minusculo_nao_conta_como_vogal_para_maiuscula():
    # 'a' minúsculo entre 'B' e 'A'? 'A' é vogal -> inválido para o 'a' central
    assert get_closest_vowel("BaA") == ""


def test_r1_consoante_maiuscula_nao_e_vogal():
    assert get_closest_vowel("BBB") == ""


# Vogal 'y' não está no conjunto de vogais

def test_r1_y_nao_e_vogal_em_yogurt_retorna_u_nao_y():
    assert get_closest_vowel("yogurt") == "u"


def test_r1_y_entre_consoantes_nao_e_vogal():
    assert get_closest_vowel("bybyb") == ""


def test_r1_y_nao_conta_como_vizinho_vogal():
    # 'a' com vizinhos 'y' (não-vogal) e 'b' -> válido
    assert get_closest_vowel("bbyab") == "a"


# Entradas com caracteres não-letra não são tratadas pela regra (fora do
# escopo: a docstring assume apenas letras), mas o comportamento atual é fixado.

def test_r1_digito_entre_vogal_e_consoante_nao_e_vogal():
    # '1' é tratado como não-vogal (consoante) pelo código atual
    assert get_closest_vowel("b1a1b") == "a"


def test_r1_espaco_tratado_como_consoante():
    assert get_closest_vowel("b a b") == "a"


def test_r1_string_somente_vogais_retorna_vazio():
    assert get_closest_vowel("aeiou") == ""


def test_r1_string_somente_vogais_maiusculas_retorna_vazio():
    assert get_closest_vowel("AEIOU") == ""


# Vogal presente apenas no índice inválido (início/fim) -> ""

def test_r1_unica_vogal_no_inicio_retorna_vazio():
    assert get_closest_vowel("abbbb") == ""


def test_r1_unica_vogal_no_fim_retorna_vazio():
    assert get_closest_vowel("bbbba") == ""


# Entradas inválidas: tipo não string

@pytest.mark.parametrize("entrada", [None, 123, 3.14, ["a", "b", "c"]])
def test_r1_entrada_nao_string_levanta_excecao(entrada):
    # len() de None/int/float levanta TypeError; list passa em len mas
    # word[i] retorna elementos que não estão no conjunto de vogais -> ""
    if isinstance(entrada, list):
        assert get_closest_vowel(entrada) == ""
    else:
        with pytest.raises(TypeError):
            get_closest_vowel(entrada)
