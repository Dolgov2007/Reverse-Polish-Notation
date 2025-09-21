# АЛГОРИТМ СОРТИРОВОЧНОЙ СТАНЦИИ
def toReversePolishNotation(input):
    input = input.replace(' ', '')

    stack = []
    output = []
    temp = ''
    
    for c in input:
        # если число
        if c.isdigit():
            if temp.isdigit():
                temp = output[-1]
                output.pop()
                temp += c
                output.append(temp)
            else:
                output.append(c)

        # если скобки
        elif c =='(':
            stack.append(c)
        elif c ==')':
            while stack[-1] != '(':
                output.append(stack.pop())
            stack.pop()

        # если оператор
        else:
            # если отсутствует оператор в стэке
            if len(stack) == 0 or stack[-1] == '(':
                stack.append(c)
                temp = c
                continue

            # операторы низкого приоритета (+-)
            elif c in '+-':
                while len(stack) != 0:
                    output.append(stack.pop())
                stack.append(c)

            # операторы высокого приоритета (*/)
            else:
                if stack[-1] in '+-':
                    stack.append(c)
                    temp = c
                    continue
                if stack[-1] in '*/':
                    while stack[-1] not in '+-':
                        output.append(stack.pop())
                        if len(stack) == 0:
                            break
                    stack.append(c)
        temp = c

    while len(stack) != 0:
        output.append(stack.pop())

    return output

# ПОДСЧËТ ПО ОБРАТНОЙ ПОЛЬСКОЙ НОТАЦИИ
def calculate(input):
    stack = []
    for c in input:
        if c.isdigit():
            stack.append(int(c))
        else:
            a = stack.pop()
            b = stack.pop()
            if c == '+':
                stack.append(a + b)
            elif c == '-':
                stack.append(b - a)
            elif c == '*':
                stack.append(a * b)
            elif c == '/':
                stack.append(b / a)

    return round(stack[0], 2)


print('Введите исходное выражение: ')
input = input()

a = (toReversePolishNotation(input))
print('Обратная польская нотация: ', a)

print('Значение выражения: ', calculate(a))