def is_operator(token):
    return token in "+*/-"

def evalueer_postfix(expressie):
    s = []
    for e in expressie:
        if is_operator(e):
            x = s.pop()
            y = s.pop()
            if e == "+":
                s.append(x + y)
            elif e == "*":
                s.append(x * y)
            elif e == "-":
                s.append(x - y)
            elif e == "/":
                s.append(x / y)
            else:
                return ValueError("Onbekende operator")
        else:
            s.append(float(e))

    return s[0]

def infix_naar_postfix(expressie):
    s = []
    postfix = []

    for e in expressie:
        if is_operator(e):
            while len(s) > 0 and heeft_prioriteit(s[-1]) >= heeft_prioriteit(e):
                postfix.append(s.pop())
            s.append(e)

        elif e == "(":
            s.append(e)
        elif e == ")":
            while s[-1] != "(":
                postfix.append(s.pop())
            s.pop()
        else:
            postfix.append(e)

    while len(s) > 0:
        postfix.append(s.pop())

    return postfix


def heeft_prioriteit(token):
    prioriteiten = {
        "+": 1,
        "-": 1,
        "*": 2,
        "/": 2,
        "(": 0
    }
    return prioriteiten.get(token)

def rekenmachine(s):
    return evalueer_postfix(infix_naar_postfix(s.split()))


if __name__ == "__main__":
    print(evalueer_postfix(["3", "5", "+"]))
    print(evalueer_postfix(["3", "5", "-"]))
    print(evalueer_postfix(["3", "5", "*"]))
    print(evalueer_postfix(["3", "5", "/"]))
    print(infix_naar_postfix(["3", "+", "5"]))
    print(infix_naar_postfix(["3", "+", "5" , "*", "2"]))
    print(infix_naar_postfix(["(", "3", "+", "5" , ")", "*", "2"]))
    print("Geef expressie")
    exp = input()
    tokens = exp.split()
    postfix = infix_naar_postfix(tokens)
    print(f"{exp} = {evalueer_postfix(postfix)}")


