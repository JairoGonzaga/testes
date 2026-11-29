from functools import reduce


def Strongest_Extension(class_name, extensions):
    """Retorna 'ClassName.ExtensionMaisForte' usando redução (fold) sobre a lista.

    Força = (quantidade de maiúsculas) - (quantidade de minúsculas).
    Em caso de empate, mantém a extensão que aparece primeiro na lista.
    """

    def strength(ext):
        upper = sum(1 for ch in ext if ch.isupper())
        lower = sum(1 for ch in ext if ch.islower())
        return upper - lower

    def pick(best, candidate):
        # 'best' é a extensão atual mais forte; só troca se o candidato for
        # estritamente mais forte, preservando a ordem em caso de empate.
        return candidate if strength(candidate) > strength(best) else best

    if not extensions:
        return f"{class_name}."

    strongest = reduce(pick, extensions)
    return f"{class_name}.{strongest}"
