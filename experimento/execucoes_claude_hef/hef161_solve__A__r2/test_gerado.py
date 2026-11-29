import pytest
from alvo import solve


# R1 — Inverter o caso das letras; manter não-letras; se não houver letras, inverter a string.

def test_r1_inverte_caso_minusculas_para_maiusculas():
    # Regra R1: letras minúsculas viram maiúsculas (exemplo da docstring)
    assert solve("ab") == "AB"


def test_r1_inverte_caso_maiusculas_para_minusculas():
    # Regra R1: letras maiúsculas viram minúsculas
    assert solve("AB") == "ab"


def test_r1_inverte_caso_misto_com_nao_letras_preservadas():
    # Regra R1: não-letras são mantidas; letras têm o caso invertido (exemplo da docstring)
    assert solve("#a@C") == "#A@c"


def test_r1_inverte_caso_em_string_com_letras_e_digitos():
    # Regra R1: dígitos são não-letras e permanecem; letras invertem caso
    assert solve("aB1c") == "Ab1C"


def test_r1_string_com_letras_nao_e_invertida_como_um_todo():
    # Regra R1: com letras presentes, a string NÃO é revertida; apenas o caso muda
    assert solve("ab") != "ba"
    assert solve("ab") == "AB"


def test_r1_sequencia_de_letras_mantem_posicoes():
    # Regra R1: a posição de cada caractere é preservada
    assert solve("aBcDeF") == "AbCdEf"


# R1 (fronteira) — Entrada sem letras: inverter a string.

def test_r1_sem_letras_apenas_digitos_inverte_string():
    # Regra R1 (sem letras -> reverter): exemplo da docstring
    assert solve("1234") == "4321"


def test_r1_sem_letras_com_simbolos_inverte_string():
    # Regra R1 (sem letras -> reverter): não-letras invertidas na ordem
    assert solve("#@!") == "!@#"


def test_r1_sem_letras_com_espacos_inverte_string():
    # Regra R1 (sem letras -> reverter): espaços também são revertidos
    assert solve("1 2 3") == "3 2 1"


# R1 (fronteira) — Valores-limite de tamanho.

def test_r1_string_vazia_retorna_vazia():
    # Regra R1: sem letras, a string (vazia) é revertida, resultando em vazia
    assert solve("") == ""


def test_r1_um_unico_caractere_letra_minuscula():
    # Regra R1: caractere único letra tem seu caso invertido
    assert solve("a") == "A"


def test_r1_um_unico_caractere_letra_maiuscula():
    # Regra R1: caractere único letra tem seu caso invertido
    assert solve("Z") == "z"


def test_r1_um_unico_caractere_nao_letra_permanece():
    # Regra R1: sem letras, reverter um caractere único não altera nada
    assert solve("!") == "!"


# R1 — Preservação do comprimento.

@pytest.mark.parametrize("entrada", ["abc", "A1b2", "#a@C", "1234", "", "x y z"])
def test_r1_comprimento_da_saida_igual_ao_da_entrada(entrada):
    # Regra R1: o resultado sempre tem o mesmo número de caracteres
    assert len(solve(entrada)) == len(entrada)
