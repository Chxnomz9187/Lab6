class Calculator:
    def add(self, num1, num2):
        return num1 + num2

    def minus(self, num1, num2):
        return num1 - num2

    def multiply(self, num1, num2):
        return num1 * num2

    def divide(self, num1, num2):
        if num2 == 0:
            print("Can not divide")
        return num1 / num2

    def power(self, num1, num2):
        return num1 ** num2

    def root(self, num1, num2):
        if num2 == 0:
            raise Exception("Can not calculate")
        return num1 ** (1/num2)


calc = Calculator()

try:
    num1 = float(input("Input number 1 : "))
    num2 = float(input("Input number 2 : "))

    print("+ , - , * , / , ** , root")
    choose = input("Please select : ")

    if choose == '+':
        result = calc.add(num1, num2)
        print(f"Result : {result}")

    elif choose == '-':
        result = calc.minus(num1, num2)
        print(f"Result : {result}")

    elif choose == '*':
        result = calc.multiply(num1, num2)
        print(f"Result : {result}")

    elif choose == '/':
        result = calc.divide(num1, num2)
        print(f"Result : {result}")

    elif choose == '**':
        result = calc.power(num1, num2)
        print(f"Result : {result}")

    elif choose == 'root':
        result = calc.root(num1, num2)
        print(f"Result : {result}")

    else:
        raise ValueError

except ValueError:
    print("Input error")
