


#creating a simple calculator

class Calculator:

    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2



    def add(self):
       return self.num1 + self.num2

    def sub(self):
        return self.num1 - self.num2

    def multiply(self,):
        return self.num1 * self.num2

    def divide(self):
        return self.num1 / self.num2

    def modulus(self):
        return self.num1 % self.num2


calc = Calculator(400, 57)


print("Answer:", calc.add())
print("Answer:", calc.sub())
print("Answer", calc.multiply())
print("Answer:", calc.divide())
print("Answer:", calc.modulus())



def add(n1,n2):
    return n1 + n2

print(add(2,3))

def multipy(n1, n2):
    return n1 * n2
print(multipy(57,7))

def devide(a,b):
    return a/b
print(devide(3222,11))








