from functools import reduce


def Strongest_Extension(class_name, extensions):
    # Estratégia alternativa: calcula a força de cada extensão com reduce
    # e escolhe o máximo via reduce, mantendo a primeira ocorrência em empates.

    def strength(ext):
        # CAP - SM, contando letras maiúsculas e minúsculas
        cap = sum(1 for c in ext if c.isupper())
        sm = sum(1 for c in ext if c.islower())
        return cap - sm

    def better(best, candidate):
        # Mantém 'best' em caso de empate (primeira ocorrência na lista)
        return candidate if strength(candidate) > strength(best) else best

    if not extensions:
        return class_name

    strongest = reduce(better, extensions)
    return f"{class_name}.{strongest}"
