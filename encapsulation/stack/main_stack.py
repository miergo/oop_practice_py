from Stack import *

oStack = Stack()

print(oStack.get_size())
for i in range(10):
    oStack.push(i)

print(oStack.get_size())

print(oStack.peek())
print(oStack.pop())

print(oStack.get_size())
print(oStack.peek())
print(oStack.show())
