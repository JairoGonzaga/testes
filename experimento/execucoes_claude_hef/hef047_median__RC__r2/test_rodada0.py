import pytest
from alvo import median


# R1 — Lista de tamanho ímpar: retorna o elemento central após ordenar.
def test_r1_exemplo_docstring_impar():
    # Exemplo da docstring: [3, 1, 2, 4, 5] -> 3 (inteiro)
    resultado = median([3, 1, 2, 4, 5])
    assert resultado == 3
    assert isinstance(resultado, int)


# R1 — Lista de tamanho par: retorna a média dos dois centrais como float.


# R1 — Ramo ímpar: lista com um único elemento.
def test_r1_um_elemento():
    resultado = median([7])
    assert resultado == 7
    assert isinstance(resultado, int)


# R1 — Ramo par: lista com dois elementos (menor caso par).
def test_r1_dois_elementos():
    resultado = median([1, 2])
    assert resultado == 1.5
    assert isinstance(resultado, float)


# R1 — Ramo ímpar: três elementos, mediana no meio após ordenação.
def test_r1_tres_elementos_ordem_invertida():
    assert median([9, 5, 1]) == 5


# R1 — Ramo par: dois elementos iguais -> média igual ao valor.
def test_r1_par_elementos_iguais():
    resultado = median([4, 4])
    assert resultado == 4.0
    assert isinstance(resultado, float)


# R1 — Ramo par: valores ímpares a média retorna float não truncado.
def test_r1_par_media_fracionaria():
    resultado = median([1, 4])
    assert resultado == 2.5
    assert isinstance(resultado, float)


# R1 — Ramo par: a média é dividida por 2.0 (retorno float mesmo com inteiros).
def test_r1_par_retorno_float_mesmo_com_inteiros_pares():
    resultado = median([2, 4, 6, 8])
    assert resultado == 5.0
    assert isinstance(resultado, float)


# R1 — Ordenação: entrada já ordenada crescente.
def test_r1_entrada_ja_ordenada():
    assert median([1, 2, 3, 4, 5]) == 3


# R1 — Ordenação: entrada ordenada decrescente.
def test_r1_entrada_ordenada_decrescente():
    assert median([5, 4, 3, 2, 1]) == 3


# R1 — Ordenação: lista com valores repetidos.
def test_r1_valores_repetidos_impar():
    assert median([2, 2, 2, 5, 9]) == 2


# R1 — Ordenação: lista com valores repetidos em tamanho par.
def test_r1_valores_repetidos_par():
    assert median([1, 1, 3, 3]) == 2.0


# R1 — Valores negativos no ramo ímpar.
def test_r1_negativos_impar():
    assert median([-5, -1, -3]) == -3


# R1 — Valores negativos no ramo par.
def test_r1_negativos_par():
    resultado = median([-4, -2])
    assert resultado == -3.0
    assert isinstance(resultado, float)


# R1 — Mistura de negativos e positivos no ramo par (média cruza zero).
def test_r1_misto_negativo_positivo_par():
    assert median([-10, 10]) == 0.0


# R1 — Floats na entrada no ramo ímpar: retorna o próprio elemento.
def test_r1_floats_impar():
    assert median([1.5, 0.5, 2.5]) == 1.5


# R1 — Floats na entrada no ramo par.
def test_r1_floats_par():
    resultado = median([1.0, 2.0, 3.0, 4.0])
    assert resultado == 2.5
    assert isinstance(resultado, float)


# R1 — Ramo par com elementos extremos grandes e pequenos.
def test_r1_par_valores_extremos():
    assert median([-1000, 1000]) == 0.0


# R1 — Lista de tamanho par com índices limítrofes (len = 2 e len = 4 testados acima;
# aqui len = 6 explicita os índices len//2 - 1 e len//2).
def test_r1_par_indices_limitrofes_tamanho_seis():
    assert median([10, 20, 30, 40, 50, 60]) == 35.0


# R1 — Lista de tamanho ímpar com índice central em tamanho 5 (len//2 = 2).
def test_r1_impar_indice_central_tamanho_cinco():
    assert median([50, 10, 40, 20, 30]) == 30


# R1 — Entrada vazia: o código atual levanta IndexError (comportamento fixado).
def test_r1_lista_vazia_levanta_indexerror():
    with pytest.raises(IndexError):
        median([])


# R1 — A função não deve mutar a lista original (sorted cria nova lista).
def test_r1_nao_altera_lista_original():
    original = [3, 1, 2]
    median(original)
    assert original == [3, 1, 2]


# R1 — Tupla de entrada: sorted aceita iteráveis, retorno segue as mesmas regras.
def test_r1_aceita_tupla_como_iteravel():
    assert median((3, 1, 2)) == 2


# R1 — Iterável não-lista (range): sorted aceita, resultado consistente.
def test_r1_aceita_range():
    assert median(range(1, 6)) == 3
