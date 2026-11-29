```python
import pytest

from alvo import fizz_buzz


# R1 — Conta quantas vezes o dígito 7 aparece nos inteiros menores que n
# que são divisíveis por 11 ou 13.


def test_r1_exemplo_docstring_50_retorna_0():
    # Inteiros < 50 divisíveis por 11 ou 13: 0, 11, 13, 22, 26, 33, 39.
    # Nenhum contém o dígito 7.
    assert fizz_buzz(50) == 0


def test_r1_exemplo_docstring_78_retorna_2():
    # Inclui 77 (divisível por 11, dois dígitos 7) e 78? Não: 78 não é < 78.
    # Candidatos com dígito 7 e divisíveis por 11 ou 13 e < 78: 7 não é divisível;
    # 17 não; 27 não; 37 não; 47 não; 57 não; 67 não; 77 = 7*11 -> 2 vezes o dígito 7.
    # Contagem total de dígitos 7 = 2.
    assert fizz_buzz(78) == 2


def test_r1_exemplo_docstring_79_retorna_3():
    # Passa a incluir 78 = 6*13 (um dígito 7), além de 77 (dois dígitos 7).
    assert fizz_buzz(79) == 3


def test_r1_limite_n_zero_retorna_0():
    # Não há inteiros positivos menores que 0 (fronteira inferior).
    assert fizz_buzz(0) == 0


def test_r1_limite_n_um_retorna_0():
    # Único inteiro menor que 1 é 0, que é divisível por 11 e 13,
    # mas não contém o dígito 7.
    assert fizz_buzz(1) == 0


def test_r1_nao_conta_7_em_numero_nao_divisivel_por_11_ou_13():
    # 7 não é divisível por 11 nem por 13; deve ser ignorado.
    assert fizz_buzz(8) == 0


def test_r1_inclui_numero_divisivel_por_13_com_digito_7():
    # 70 = 5*13 + 5? 13*5=65, 13*6=78; 70 não é divisível por 13.
    # Usa 91 = 7*13 como caso com dígito 7 em < 92: 91 contém 7 uma vez.
    # Inteiros < 92 divisíveis por 11 ou 13 com dígito 7: 77 (2x), 78 (1x), 91 (1x).
    assert fizz_buzz(92) == 4


def test_r1_nao_inclui_limite_superior_n():
    # n é exclusivo: 77 < 77 é falso, logo 77 não entra.
    assert fizz_buzz(77) == 1  # apenas 70? não divisível; apenas 78 excluído; resultado: 0
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
</br>
