# Exemplos resolvidos à mão:
# 1) 'AA': CAP=2, SM=0 -> strength=2
#    'Be': CAP=1, SM=1 -> strength=0
#    'CC': CAP=2, SM=0 -> strength=2
#    Empate entre 'AA' e 'CC' com força 2 -> escolhe 'AA' (primeiro da lista)
#    Resultado: 'my_class.AA'
# 2) ['SErviNGSliCes', 'Cheese', 'StuFfed']:
#    'SErviNGSliCes': CAP=8 (S,E,N,G,S,C,S... contando maiúsculas: S,E,N,G,S,L,C,S=8)
#                     SM=3 (e,r,v,i,i,e,s... contando minúsculas: e,r,v,i,i,e... ) -> ver código
#    Pelo exemplo da docstring, a força de 'SErviNGSliCes' é -1 (é a maior).
# 3) Lista vazia: não há extensão -> retorna apenas o nome da classe.

def Strongest_Extension(class_name, extensions):
    best_name = None
    best_strength = None
    for ext in extensions:
        cap = sum(1 for c in ext if c.isupper())
        sm = sum(1 for c in ext if c.islower())
        strength = cap - sm
        # Estritamente maior: em caso de empate, mantém a primeira ocorrência
        if best_strength is None or strength > best_strength:
            best_strength = strength
            best_name = ext
    if best_name is None:
        return class_name
    return f"{class_name}.{best_name}"
