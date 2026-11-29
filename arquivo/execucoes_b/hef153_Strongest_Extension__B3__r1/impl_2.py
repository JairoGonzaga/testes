from functools import reduce


def _strength(extension):
    # Pontuação = (quantidade de maiúsculas) - (quantidade de minúsculas),
    # calculada por redução sobre os caracteres em vez de contagens diretas.
    return reduce(
        lambda acc, ch: acc + (1 if ch.isupper() else -1 if ch.islower() else 0),
        extension,
        0,
    )


def Strongest_Extension(class_name, extensions):
    # Seleciona a extensão de maior força mantendo a primeira ocorrência
    # em caso de empate: max() já retorna o primeiro elemento de maior chave.
    strongest = max(extensions, key=_strength)
    return f"{class_name}.{strongest}"
