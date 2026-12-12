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