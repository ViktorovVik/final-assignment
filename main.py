def is_cbs(lisp_reference: str) -> bool:
    balance = 0

    for symbol in lisp_reference:
        if symbol == "(":
            balance += 1
        elif symbol == ")":
            balance -= 1
        else:
            return False

        if balance < 0:
            return False

    return balance == 0

def need_to_move(lisp_reference: str) -> int:
    if any(symbol not in "()" for symbol in lisp_reference):
        return -1

    if lisp_reference.count("(") != lisp_reference.count(")"):
        return -1

    balance = 0
    moves = 0

    for symbol in lisp_reference:
        if symbol == "(":
            balance += 1
        else:
            balance -= 1

        if balance < 0:
            moves += 1
            balance = 0

    return moves


if __name__ == "__main__":
    print(is_cbs("()()"))
    print(is_cbs("(())()"))
    print(is_cbs("(())"))
    print(is_cbs("()"))
    print(is_cbs(")("))
    print(is_cbs("()("))
    print(is_cbs(")))"))

    print(is_cbs("((()))"))
    print(is_cbs("())("))
    print(is_cbs("(()"))

    print("\nTesting need_to_move:")

    # Пример из задания
    print(need_to_move("())()()("))

    # Собственные примеры
    print(need_to_move("(())"))
    print(need_to_move(")("))
    print(need_to_move("))(("))
    print(need_to_move(")))((("))
    print(need_to_move("(()"))