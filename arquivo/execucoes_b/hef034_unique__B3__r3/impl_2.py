def unique(l: list):
    """Return sorted unique elements in a list
    >>> unique([5, 3, 5, 2, 3, 3, 9, 0, 123])
    [0, 2, 3, 5, 9, 123]
    """
    # Estratégia alternativa: construir uma árvore binária de busca (BST)
    # inserindo os elementos; a travessia in-order produz a ordem crescente
    # sem duplicatas, sem usar set() nem sorted().

    class _Node:
        __slots__ = ("value", "left", "right")

        def __init__(self, value):
            self.value = value
            self.left = None
            self.right = None

    def _insert(root, value):
        if root is None:
            return _Node(value)
        node = root
        while True:
            if value < node.value:
                if node.left is None:
                    node.left = _Node(value)
                    break
                node = node.left
            elif value > node.value:
                if node.right is None:
                    node.right = _Node(value)
                    break
                node = node.right
            else:
                # Duplicata: já presente na árvore, ignorar.
                break
        return root

    def _in_order(root, acc):
        # Travessia iterativa in-order para evitar limite de recursão.
        stack = []
        node = root
        while stack or node is not None:
            while node is not None:
                stack.append(node)
                node = node.left
            node = stack.pop()
            acc.append(node.value)
            node = node.right
        return acc

    root = None
    for item in l:
        root = _insert(root, item)

    return _in_order(root, [])
