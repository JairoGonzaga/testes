import pytest
from alvo import largest_prime_factor


# R1 — Retorna o maior fator primo de n (n > 1, n não primo).

# --- Exemplos da docstring ---

def test_r1_docstring_example_13195_returns_29():
    assert largest_prime_factor(13195) == 29


def test_r1_docstring_example_2048_returns_2():
    assert largest_prime_factor(2048) == 2


# --- Caminho do laço: fatores primos de n dentro de range(2, n + 1) ---

def test_r1_composto_simples_4_returns_2():
    # menor composto possível: 2 * 2
    assert largest_prime_factor(4) == 2


def test_r1_composto_6_returns_3():
    # 2 * 3: maior primo é o último
    assert largest_prime_factor(6) == 3


def test_r1_composto_9_returns_3():
    # quadrado de primo ímpar
    assert largest_prime_factor(9) == 3


def test_r1_composto_15_returns_5():
    assert largest_prime_factor(15) == 5


def test_r1_composto_12_returns_3():
    # primo menor não é o maior: 12 = 2^2 * 3
    assert largest_prime_factor(12) == 3


def test_r1_potencia_de_dois_grande_returns_2():
    # is_prime(2) é o único primo e é o maior fator
    assert largest_prime_factor(1024) == 2


def test_r1_potencia_de_tres_returns_3():
    assert largest_prime_factor(27) == 3


def test_r1_produto_de_primos_distintos_returns_maior():
    # 2 * 3 * 5 * 7 = 210
    assert largest_prime_factor(210) == 7


def test_r1_multiplos_fatores_repetidos_returns_maior():
    # 2^3 * 5^2 = 200
    assert largest_prime_factor(200) == 5


def test_r1_maior_primo_no_meio_da_fatoracao():
    # 3 * 97 * 2 = 582 -> maior primo é 97
    assert largest_prime_factor(582) == 97


def test_r1_grande_composto_semiprimo():
    # 101 * 103 = 10403
    assert largest_prime_factor(10403) == 103


def test_r1_n_igual_a_dois_primo_retorna_dois():
    # Fora do contrato (n não primo), mas o código atual retorna o próprio primo.
    assert largest_prime_factor(2) == 2


def test_r1_n_igual_a_tres_primo_retorna_tres():
    assert largest_prime_factor(3) == 3


def test_r1_n_primo_retorna_o_proprio_n():
    # Fora do contrato (n não deve ser primo), mas o comportamento atual é retornar n.
    assert largest_prime_factor(13) == 13
    assert largest_prime_factor(97) == 97


# --- Valores-limite de n ---

def test_r1_limite_inferior_n_igual_a_dois():
    assert largest_prime_factor(2) == 2


def test_r1_limite_logo_acima_do_inferior_n_igual_a_tres():
    assert largest_prime_factor(3) == 3


def test_r1_limite_n_igual_a_quatro_menor_composto():
    assert largest_prime_factor(4) == 2


# --- Caminho is_prime: k < 2 -> False ---

def test_r1_is_prime_k_menor_que_dois_nao_entra_como_fator():
    # n = 1: range(2, 2) vazio, laço não executa, retorna o inicial 1
    assert largest_prime_factor(1) == 1


def test_r1_is_prime_zero_e_um_nunca_sao_fatores():
    # n = 0: range(2, 1) vazio, retorna 1
    assert largest_prime_factor(0) == 1


def test_r1_is_prime_negativo_retorna_inicial():
    # n negativo: range(2, n + 1) vazio, retorna 1
    assert largest_prime_factor(-5) == 1
    assert largest_prime_factor(-100) == 1


# --- Caminho is_prime: laço com return False (divisor encontrado) ---

def test_r1_is_prime_divisor_encontrado_rejeita_composto_4():
    # j = 4 é composto (2 divide 4) -> is_prime retorna False
    assert largest_prime_factor(4) == 2


def test_r1_is_prime_rejeita_composto_com_divisor_grande():
    # 25 = 5 * 5; j = 25 composto, is_prime(5) True
    assert largest_prime_factor(25) == 5


# --- Caminho is_prime: laço sem divisor -> return True ---

def test_r1_is_prime_aceita_primo_pequeno_3():
    assert largest_prime_factor(6) == 3


def test_r1_is_prime_aceita_primo_grande_como_fator():
    # 7919 é primo; 7919 * 2 = 15838
    assert largest_prime_factor(15838) == 7919


# --- Caso em que is_prime(k) com k - 1 <= 2 (range(2, k - 1) vazio) ---

def test_r1_is_prime_k_igual_a_dois_range_vazio_retorna_true():
    # Para k = 2, range(2, 1) é vazio -> True; 2 é fator de 4
    assert largest_prime_factor(4) == 2


def test_r1_is_prime_k_igual_a_tres_range_vazio_retorna_true():
    # Para k = 3, range(2, 2) é vazio -> True; 3 é fator de 9
    assert largest_prime_factor(9) == 3


# --- Atualização de largest via max ---

def test_r1_max_mantem_maior_primo_encontrado_tarde():
    # divisores primos aparecem em ordem crescente; o último é o maior
    assert largest_prime_factor(2 * 3 * 11) == 11


def test_r1_max_nao_regride_com_primos_menores_depois():
    # 1 é o valor inicial; primos são sempre >= 2 e ascendentes
    assert largest_prime_factor(30) == 5


# --- Entradas inválidas / não tratadas pelo código atual ---

def test_r1_entrada_nao_inteira_float_levanta_typeerror():
    # range(2, n + 1) exige inteiro
    with pytest.raises(TypeError):
        largest_prime_factor(12.0)


def test_r1_entrada_nao_numerica_levanta_typeerror():
    with pytest.raises(TypeError):
        largest_prime_factor("12")


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        largest_prime_factor(None)


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import largest_prime_factor


# R1 — Fixação adicional: valor inicial do acumulador (linha 19) e
# caminho de is_prime para k < 2 (linha 13), via entradas sem fator primo.

def test_r1_inicial_acumulador_n_zero_retorna_um_nao_dois():
    # Sem nenhum j em range(2, 1), largest permanece 1 (não 2).
    assert largest_prime_factor(0) == 1


def test_r1_inicial_acumulador_n_um_retorna_um_nao_dois():
    # range(2, 2) vazio; retorno deve ser exatamente 1.
    assert largest_prime_factor(1) == 1


def test_r1_inicial_acumulador_n_negativo_retorna_um_nao_dois():
    assert largest_prime_factor(-1) == 1
    assert largest_prime_factor(-2) == 1
    assert largest_prime_factor(-7) == 1


def test_r1_inicial_acumulador_retorno_nunca_e_dois_para_entrada_sem_primos():
    # Garante que o valor inicial não vaza como 2 em nenhuma entrada vazia.
    for n in (-3, -1, 0, 1):
        assert largest_prime_factor(n) != 2
        assert largest_prime_factor(n) == 1


def test_r1_is_prime_k_menor_que_dois_rejeitado_via_n_um():
    # Com n = 1, is_prime nunca é consultado com k < 2 pelo laço;
    # o retorno 1 confirma que nenhum divisor espúrio (0 ou 1) foi aceito.
    assert largest_prime_factor(1) == 1


def test_r1_is_prime_zero_e_um_nao_viram_fator_em_entrada_composta():
    # n = 4: j percorre 2, 3, 4. Se is_prime(1) fosse True, 1 seria
    # candidato, mas max(largest, 1) não altera 2; teste fixa 2.
    assert largest_prime_factor(4) == 2


def test_r1_is_prime_nao_aceita_um_como_primo_em_composto_de_dois():
    # 2 * 2 = 4: o maior primo é 2, nunca 1.
    result = largest_prime_factor(4)
    assert result == 2
    assert result != 1


def test_r1_resultado_nao_menor_que_dois_para_compostos():
    # Para todo composto n > 1, o resultado é um primo >= 2.
    for n in (4, 6, 8, 9, 10, 12, 15, 100):
        assert largest_prime_factor(n) >= 2


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import largest_prime_factor


# R1 — Valor inicial do acumulador `largest` (linha 19).
# Para entradas em que range(2, n + 1) não contém nenhum fator primo,
# o retorno deve ser exatamente 1 (e não 2, como na mutação).

def test_r1_acumulador_inicial_n_zero_exatamente_um():
    assert largest_prime_factor(0) == 1


def test_r1_acumulador_inicial_n_um_exatamente_um():
    assert largest_prime_factor(1) == 1


def test_r1_acumulador_inicial_n_menos_um_exatamente_um():
    assert largest_prime_factor(-1) == 1


def test_r1_acumulador_inicial_n_menos_dois_exatamente_um():
    assert largest_prime_factor(-2) == 1


def test_r1_acumulador_inicial_n_menos_sete_exatamente_um():
    assert largest_prime_factor(-7) == 1


def test_r1_acumulador_inicial_nunca_dois_para_entrada_vazia():
    for n in (-100, -3, -1, 0, 1):
        assert largest_prime_factor(n) == 1
        assert largest_prime_factor(n) != 2


def test_r1_acumulador_inicial_vazio_e_identico_ao_default_um():
    # Ambos os casos vazios devolvem o mesmo valor sentinela 1.
    assert largest_prime_factor(0) == largest_prime_factor(1) == 1
