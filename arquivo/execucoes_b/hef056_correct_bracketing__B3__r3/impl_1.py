def correct_bracketing(brackets: str):
    depth = 0
    for ch in brackets:
        if ch == "<":
            depth += 1
        elif ch == ">":
            depth -= 1
            if depth < 0:
                return False
    return depth == 0
