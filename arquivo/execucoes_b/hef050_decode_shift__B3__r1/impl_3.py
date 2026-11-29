def decode_shift(s: str):
    # Exemplos resolvidos à mão (encode_shift desloca +5; decode desloca -5, mod 26 em 'a'..'z'):
    # "fgh" -> encode: f->k, g->l, h->m -> "klm"; decode("klm") = "fgh"
    # "abc" -> encode: a->f, b->g, c->h -> "fgh"; decode("fgh") = "abc"
    # "vwxyz" -> encode: v->a, w->b, x->c, y->d, z->e -> "abcde"; decode("abcde") = "vwxyz"
    return "".join(
        [chr(((ord(ch) - 5 - ord("a")) % 26) + ord("a")) for ch in s]
    )
