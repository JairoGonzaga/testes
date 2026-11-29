from typing import List

import pytest

from alvo import filter_by_prefix


# R1 — Filtrar a lista de strings mantendo apenas as que começam com o prefixo dado.


def test_r1_lista_vazia_retorna_lista_vazia():
    # Regra R1: exemplo da docstring com lista vazia de entrada.
    assert filter_by_prefix([], 'a') == []


def test_r1_filtra_strings_que_comecam_com_prefixo():
    # Regra R1: exemplo da docstring — somente 'abc' e 'array' começam com 'a'.
    assert filter_by_prefix(['abc', 'bcd', 'cde', 'array'], 'a') == ['abc', 'array']


def test_r1_nenhuma_string_comeca_com_prefixo_retorna_lista_vazia():
    # Regra R1: quando nenhum item atende ao prefixo, o resultado é vazio.
    assert filter_by_prefix(['bcd', 'cde', 'xyz'], 'a') == []


def test_r1_todas_strings_comecam_com_prefixo_retornam_todas():
    # Regra R1: quando todos os itens atendem ao prefixo, todos são mantidos.
    assert filter_by_prefix(['abc', 'abd', 'a'], 'a') == ['abc', 'abd', 'a']


def test_r1_preserva_ordem_original_dos_elementos():
    # Regra R1: a filtragem deve manter a ordem relativa da entrada.
    assert filter_by_prefix(['ab', 'xa', 'ac', 'ad'], 'a') == ['ab', 'ac', 'ad']


def test_r1_prefixo_deve_ser_inicio_da_string_nao_contido_no_meio():
    # Regra R1: "começar com" o prefixo — ocorrência no meio não conta.
    assert filter_by_prefix(['bab', 'bca', 'ba'], 'a') == []


def test_r1_string_igual_ao_prefixo_comeca_com_prefixo():
    # Regra R1 (valor-limite): uma string igual ao prefixo começa com ele.
    assert filter_by_prefix(['abc', 'ab'], 'ab') == ['abc', 'ab']


def test_r1_prefixo_vazio_mantem_todas_as_strings():
    # Regra R1 (valor-limite): toda string começa com o prefixo vazio.
    assert filter_by_prefix(['abc', '', 'xyz'], '') == ['abc', '', 'xyz']


def test_r1_distingue_maiusculas_de_minusculas():
    # Regra R1: a comparação de prefixo é a correspondência literal dos caracteres.
    assert filter_by_prefix(['Abc', 'abc'], 'a') == ['abc']


def test_r1_retorna_nova_lista_de_tipo_list():
    # Regra R1: o retorno é uma lista de strings.
    resultado = filter_by_prefix(['abc', 'bcd'], 'a')
    assert isinstance(resultado, list)
    assert all(isinstance(s, str) for s in resultado)
