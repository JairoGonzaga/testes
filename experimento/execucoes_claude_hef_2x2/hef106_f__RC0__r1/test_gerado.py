import pytest
from alvo import f


# R1 - Caso de exemplo da docstring
def test_r1_exemplo_docstring_f5():
    assert f(5) == [1, 2, 6, 24, 15]


# R1 - Entrada zero: laço não executa, lista vazia
def test_r1_n_zero_retorna_lista_vazia():
    assert f(0) == []


# R1 - Entrada negativa: range vazio, lista vazia
def test_r1_n_negativo_retorna_lista_vazia():
    assert f(-1) == []


def test_r1_n_negativo_grande_retorna_lista_vazia():
    assert f(-10) == []


# R1 - Limite inferior: n=1 (único elemento, índice ímpar -> soma 1..1 = 1)
def test_r1_n_um_retorna_soma_ate_1():
    assert f(1) == [1]


# R1 - Limite: n=2 (primeiro índice par -> fatorial de 2 = 2)
def test_r1_n_dois_primeiro_par_fatorial():
    assert f(2) == [1, 2]


# R1 - Limite: n=3 (primeiro ímpar após par)
def test_r1_n_tres_fronteira_par_impar():
    assert f(3) == [1, 2, 6]


# R1 - Limite: n=4 (fatorial de 4 = 24)
def test_r1_n_quatro_fatorial_de_quatro():
    assert f(4) == [1, 2, 6, 24]


# R1 - Limite: n=5 (soma 1..5 = 15 no último ímpar)
def test_r1_n_cinco_soma_no_ultimo_impar():
    assert f(5) == [1, 2, 6, 24, 15]


# R1 - Ímpares: soma de 1 a i
def test_r1_indices_impares_sao_somas_triangulares():
    resultado = f(9)
    assert resultado[0] == 1    # i=1 -> soma 1
    assert resultado[2] == 6    # i=3 -> soma 1+2+3
    assert resultado[4] == 15   # i=5 -> soma 1..5
    assert resultado[6] == 28   # i=7 -> soma 1..7
    assert resultado[8] == 45   # i=9 -> soma 1..9


# R1 - Pares: fatorial de i
def test_r1_indices_pares_sao_fatoriais():
    resultado = f(10)
    assert resultado[1] == 2        # 2!
    assert resultado[3] == 24       # 4!
    assert resultado[5] == 720      # 6!
    assert resultado[7] == 40320    # 8!
    assert resultado[9] == 3628800  # 10!


# R1 - Fatorial de 1 não é usado (i=1 é ímpar), mas o laço de fatorial de 2 é fronteira
def test_r1_fatorial_de_dois_limite_inferior_do_ramo_par():
    assert f(2)[1] == 2


# R1 - Tamanho da lista igual a n
@pytest.mark.parametrize("n", [1, 2, 3, 5, 8, 12])
def test_r1_tamanho_da_lista_igual_a_n(n):
    assert len(f(n)) == n


# R1 - Tipo de retorno
def test_r1_retorna_lista():
    assert isinstance(f(4), list)


def test_r1_retorna_lista_vazia_do_tipo_list_para_zero():
    resultado = f(0)
    assert isinstance(resultado, list)
    assert resultado == []


# R1 - Elementos são inteiros
def test_r1_elementos_sao_inteiros():
    assert all(isinstance(x, int) for x in f(7))


# R1 - Valores de referência para faixa maior (fixa comportamento atual)
def test_r1_faixa_maior_valores_fixos():
    assert f(12) == [
        1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800, 66, 479001600
    ]


# R1 - Ordem: índices são preservados na sequência
def test_r1_ordem_dos_elementos_preservada():
    assert f(6) == [1, 2, 6, 24, 15, 720]


# R1 - Consistência: chamadas repetidas produzem o mesmo resultado (sem estado global)
def test_r1_chamadas_repetidas_sao_deterministicas():
    assert f(5) == f(5)


# R1 - Prefixo: f(n) é prefixo de f(n+1)
def test_r1_prefixo_consistente_entre_tamanhos():
    assert f(7)[:5] == f(5)
