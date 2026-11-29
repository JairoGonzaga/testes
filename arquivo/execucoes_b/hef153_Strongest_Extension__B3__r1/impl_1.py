def Strongest_Extension(class_name, extensions):
    strongest = None
    best_strength = None
    for ext in extensions:
        cap = sum(1 for c in ext if c.isupper())
        sm = sum(1 for c in ext if c.islower())
        strength = cap - sm
        # Estritamente maior: em caso de empate, mantém a primeira ocorrência
        if best_strength is None or strength > best_strength:
            best_strength = strength
            strongest = ext
    return f"{class_name}.{strongest}"
