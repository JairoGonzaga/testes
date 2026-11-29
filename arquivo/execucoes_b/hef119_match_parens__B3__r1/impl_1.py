def match_parens(lst):
    def is_balanced(s):
        balance = 0
        for ch in s:
            if ch == '(':
                balance += 1
            else:
                balance -= 1
                if balance < 0:
                    return False
        return balance == 0

    a, b = lst[0], lst[1]
    if is_balanced(a + b) or is_balanced(b + a):
        return 'Yes'
    return 'No'
