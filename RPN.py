# АЛГОРИТМ СОРТИРОВОЧНОЙ СТАНЦИИ
def algSort(input):
    stack = []
    output = []
    temp = ''
    for c in input:
        if c.isdigit(): # если число
            if temp.isdigit():
                temp = output[-1]
                output.pop()
                temp += c
                output.append(temp)
            else:
                output.append(c)


        elif c =='(':
            stack.append(c)
        elif c ==')':
            while stack[-1] != '(':
                output.append(stack.pop())
            stack.pop()

        else: # если оператор
            if len(stack) == 0 or stack[-1] == '(': # отсутствует оператор в стэке
                stack.append(c)
                temp = c
                continue


            elif c in '+-': # операторы низкого приоритета
                while len(stack) != 0:
                    output.append(stack.pop())
                stack.append(c)

            else: # операторы высокого приоритета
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

print('Введите исходное выражение: ')
input = input()

a = (algSort(input))
print('Обратная польская нотация: ', a)