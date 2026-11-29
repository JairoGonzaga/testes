def is_palindrome(text: str):
    # Estratégia alternativa: comparação por dois ponteiros, avançando
    # dos extremos para o centro, sem criar cópia invertida da string.
    left, right = 0, len(text) - 1
    while left < right:
        if text[left] != text[right]:
            return False
        left += 1
        right -= 1
    return True
