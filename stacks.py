
    

#To do underflow and overflow, you need to have variables which essentially limit the stack


stack = []
OverflowValue = 10
stackinput = 'STACKING'
stackpopinput = 'POPPING'
while stackinput != ''
    stackinput = input('Input a value to add to the stack or type ENTER to stop ')
    if len(stack) == 0:
        print('Error: Stack Underflow')
        break
    if len(stack) == OverflowValue:
        print('Error: Stack Overflow')
        break
    if stackinput ==  '':
        break
    else:
        stackwriting(stack stackinput)
while stackpopinput != '':
    stackpopinput = input('Input a value to POP from the stack or type ENTER to stop ')
    if len(stack) == 0:
        print('Error: Stack Underflow')
        break
    if len(stack) == OverflowValue:
        print('Error: Stack Overflow')
        break
    if stackinput ==  '':
        break
    else:
        stackpopping(stack, stackpopinput)

    
def stackpushing(stack, x):
    stack.append(x)
    print(stack)
def stackpopping(stack, stackpopinput):
    stack.pop(x)
    print(stack)
def peek(stack):
    
