try:
    first = float(input("첫 번째 숫자: "))
    operator = input("연산 기호 (+, -, *, /): ").strip()
    second = float(input("두 번째 숫자: "))

    if operator == "+":
        print("결과:", first + second)
    elif operator == "-":
        print("결과:", first - second)
    elif operator == "*":
        print("결과:", first * second)
    elif operator == "/":
        if second == 0:
            print("0으로 나눌 수 없어요.")
        else:
            print("결과:", first / second)
    else:
        print("+, -, *, / 중 하나를 입력해 주세요.")

except ValueError:
    print("숫자를 올바르게 입력해 주세요.")
    