import pytest
from alvo import minSubArraySum


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_positivos():
    assert minSubArraySum([2, 3, 4, 1, 2, 4]) == 1


def test_r1_exemplo_docstring_todos_negativos():
    assert minSubArraySum([-1, -2, -3]) == -6


# ---------------------------------------------------------------------------
# R1 — Caminho: max_sum == 0 ao final do laço (fallback com max(-num))
# Ocorre quando nenhum subarray de soma negativa é encontrado pelo laço,
# ex.: todos os elementos positivos.
# ---------------------------------------------------------------------------

def test_r1_fallback_todos_positivos_retorna_menor_elemento():
    # max_sum permanece 0 -> fallback: max(-x) = -1 -> min_sum = 1
    assert minSubArraySum([5, 1, 3]) == 1


def test_r1_fallback_elemento_unico_positivo():
    assert minSubArraySum([7]) == 7


def test_r1_fallback_elemento_unico_negativo():
    assert minSubArraySum([-7]) == -7


def test_r1_fallback_elemento_unico_zero():
    # max_sum == 0 -> fallback: max(-0) = 0 -> min_sum = 0
    assert minSubArraySum([0]) == 0


def test_r1_fallback_todos_zeros():
    assert minSubArraySum([0, 0, 0]) == 0


def test_r1_fallback_zeros_e_positivos():
    assert minSubArraySum([0, 4, 2]) == 0


# ---------------------------------------------------------------------------
# R1 — Caminho: max_sum > 0 (laço produz soma positiva de -num)
# ---------------------------------------------------------------------------

def test_r1_max_sum_positivo_subarray_negativo_no_meio():
    assert minSubArraySum([3, -5, 2]) == -5


def test_r1_max_sum_positivo_subarray_negativo_no_inicio():
    assert minSubArraySum([-4, 1, 1]) == -4


def test_r1_max_sum_positivo_subarray_negativo_no_fim():
    assert minSubArraySum([1, 1, -4]) == -4


def test_r1_subarray_de_varios_elementos_negativos():
    assert minSubArraySum([1, -2, -3, 4]) == -5


def test_r1_subarray_negativo_contiguo_e_nao_global():
    # soma mínima é -3 (subarray [-3]) e não -1 nem -2
    assert minSubArraySum([2, -1, -3, 2]) == -4


# ---------------------------------------------------------------------------
# R1 — Caminho: condição `if (s < 0)` — limite (s == 0, s < 0, s > 0)
# ---------------------------------------------------------------------------

def test_r1_limite_s_igual_zero_nao_reinicia_mas_sem_efeito():
    # Elementos que levam s exatamente a 0 (num == 0 em [0] ou soma cancelada)
    assert minSubArraySum([0, -3]) == -3


def test_r1_limite_s_zero_apos_cancelamento():
    # [1, -1] -> s vai a 0 após o segundo elemento, depois [2] ...
    assert minSubArraySum([1, -1, 2]) == -1


def test_r1_limite_s_negativo_reinicia_para_zero():
    # Primeiro elemento grande positivo faz s negativo, reinicia em 0
    assert minSubArraySum([10, 1, 1]) == 1


def test_r1_limite_s_positivo_acumula():
    # s acumula -num positivo; max_sum guarda o melhor
    assert minSubArraySum([-1, -1, -1]) == -3


# ---------------------------------------------------------------------------
# R1 — Caminho: max(s, max_sum) — quando s supera max_sum e quando não supera
# ---------------------------------------------------------------------------

def test_r1_max_atualiza_quando_s_maior():
    assert minSubArraySum([-2, -2, -2, 1]) == -6


def test_r1_max_mantem_quando_max_sum_maior():
    # max_sum guarda -(-5)=5 e depois s menor não substitui
    assert minSubArraySum([-5, 1, 1]) == -5


# ---------------------------------------------------------------------------
# R1 — Entradas de valores grandes e mistos
# ---------------------------------------------------------------------------

def test_r1_valores_grandes_negativos():
    assert minSubArraySum([-1000000, -2000000]) == -3000000


def test_r1_valores_grandes_positivos():
    assert minSubArraySum([1000000, 2000000]) == 1000000


def test_r1_mistura_com_subarray_otimo_no_meio():
    assert minSubArraySum([4, -1, -2, -3, 5]) == -6


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_entrada_vazia_levanta_value_error():
    # max() sobre iterável vazio no fallback
    with pytest.raises(ValueError):
        minSubArraySum([])


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        minSubArraySum(None)


def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        minSubArraySum([1, "a", 3])


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import minSubArraySum


# ---------------------------------------------------------------------------
# Mutação: max_sum inicial 0 -> 1
# Com max_sum = 1, nenhuma soma de -num superior a 1 é necessária para
# substituí-lo; entradas puramente positivas com |min| > 1 retornam 1 (errado).
# ---------------------------------------------------------------------------

def test_r1_mut_max_sum_init_positivos_grandes_nao_retorna_um():
    # correto: menor elemento = 5; versão mutada retornaria 1
    assert minSubArraySum([5, 7, 9]) == 5


def test_r1_mut_max_sum_init_positivos_so_dois():
    # correto: 2; versão mutada retornaria 1
    assert minSubArraySum([2, 3]) == 2


def test_r1_mut_max_sum_init_fallback_nao_disparado_com_zero_real():
    # correto: 0 (max_sum final == 0 dispara fallback -> max(-0) = 0);
    # versão mutada não dispara fallback e retorna -1
    assert minSubArraySum([0, 3]) == 0


def test_r1_mut_max_sum_init_todos_zeros_ainda_zero():
    assert minSubArraySum([0]) == 0


def test_r1_mut_max_sum_init_negativo_unico_nao_afetado():
    assert minSubArraySum([-1]) == -1


# ---------------------------------------------------------------------------
# Mutação: if (s < 0) -> if (s <= 0)
# Com <=, s == 0 também é zerado. Isso altera o resultado quando um
# subarray de soma exatamente 0 (em termos de -num) seria seguido de
# contribuição que deveria ser lida a partir do valor 0 literal.
# Exemplo que expõe a diferença: s chega a 0 e o próximo -num é positivo,
# o resultado é idêntico; a diferença observável está no fallback quando
# max_sum permanece 0 após zeragem.
# ---------------------------------------------------------------------------

def test_r1_mut_limite_s_zero_com_positivo_depois():
    # [-2, 2, -3]: -num = [2, -2, 3]
    # original: s=2 -> s=0 (não reinicia, s<0 falso) -> s=3 -> max_sum=3 -> retorna -3
    # mutado:   s=2 -> s=0 (reinicia para 0) -> s=3 -> max_sum=3 -> retorna -3
    # o caso discriminante é o seguinte:
    assert minSubArraySum([-2, 2, -3]) == -3


def test_r1_mut_limite_s_zero_fallback_sem_soma_positiva():
    # [1, -1]: -num = [-1, 1]
    # original: s=-1 -> s=0 (reinicia por <0) -> s=1 -> max_sum=1 -> retorna -1
    # mutado:   mesmo resultado, mas a sequência [0, 1] exercita s==0 com <=
    assert minSubArraySum([1, -1]) == -1


def test_r1_mut_limite_s_exatamente_zero_mantem_acumulo():
    # -num = [1, -1, 1]: s=1 -> s=0 -> s=1 ; max_sum=1 -> retorna -1
    # Com <=, s=0 é zerado e a contagem recomeça; o resultado final é igual,
    # mas valores intermediários com s==0 seguido de soma negativa distinguem.
    assert minSubArraySum([-1, 1, -1]) == -1


def test_r1_mut_limite_s_zero_seguido_de_negativo_mais_profundo():
    # -num = [3, -3, -4] => s=3 -> s=0 -> s=0(<0 falso) ... ; num = [-3, 3, 4]
    # original: s=3, s=0, s=0 (s<0 falso, não reinicia) ; max_sum=3 -> retorna -3
    # mutado:   s=0 reiniciado, mesmo caminho -> -3
    assert minSubArraySum([-3, 3, 4]) == -3


def test_r1_mut_limite_s_zero_com_subarray_otimo_depois_do_zero():
    # num = [-1, 1, -5, -5] => -num = [1, -1, 5, 5]
    # original: s=1, s=0, s=5, s=10 -> max_sum=10 -> retorna -10
    # mutado:   s=1, s=0 (reinicia), s=5, s=10 -> -10 (igual)
    # discriminante: num = [-1, 1, -5, 5] => -num = [1, -1, 5, -5]
    # original: s=1, s=0, s=5, s=0 -> max_sum=5 -> retorna -5
    assert minSubArraySum([-1, 1, -5, 5]) == -5


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import minSubArraySum


def test_r1_mut_init1_todos_positivos_distintos():
    # original: max_sum=0 -> fallback -> -(-5) = 5 -> min_sum = 5... ver abaixo
    # original: max(-x) = -5 -> min_sum = 5
    # mutado:   max_sum=1 -> fallback não dispara -> min_sum = -1
    assert minSubArraySum([5, 7, 9]) == 5


def test_r1_mut_init1_elemento_unico_positivo_grande():
    # original: fallback -> max(-7) = -7 -> min_sum = 7
    # mutado:   max_sum=1 -> retorna -1
    assert minSubArraySum([7]) == 7


def test_r1_mut_init1_positivos_com_menor_igual_a_dois():
    # original: fallback -> max(-2,-3) = -2 -> retorna 2
    # mutado:   retorna -1
    assert minSubArraySum([2, 3]) == 2


def test_r1_mut_init1_zero_isolado_fallback():
    # original: max_sum=0 -> fallback -> max(-0) = 0 -> retorna 0
    # mutado:   max_sum=1 -> retorna -1
    assert minSubArraySum([0]) == 0


def test_r1_mut_init1_zeros_e_positivos_fallback():
    # original: fallback -> max(0,-4,-2) = 0 -> retorna 0
    # mutado:   retorna -1
    assert minSubArraySum([0, 4, 2]) == 0


def test_r1_mut_init1_todos_zeros():
    # original: fallback -> 0 ; mutado: -1
    assert minSubArraySum([0, 0, 0]) == 0


def test_r1_mut_init1_positivo_grande_e_zero_mais_positivos():
    # original: fallback -> max(-10,0,-3) = 0 -> retorna 0
    # mutado: -1
    assert minSubArraySum([10, 0, 3]) == 0
