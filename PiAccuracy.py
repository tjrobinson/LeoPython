from decimal import Decimal, getcontext
import math
def pi(accuracy, precision):
    getcontext().prec = precision
    piApprox = Decimal(3)
    for n in range(1, accuracy):
        term = Decimal(4) / (Decimal(2*n) * Decimal(2*n+1) * Decimal(2*n+2))
        if n % 2 == 0:
            piApprox -= term
        else:
            piApprox += term
    return piApprox
value = pi(int(input("Accuracy: ")), int(input("Number of decimal places: ")))
print(value)
difference = value - Decimal(str(math.pi))
def accuracy():
    global value
    ACCURACY = 0
    if value >= math.pi:
        ACCURACY = Decimal(Decimal(math.pi)/Decimal(Decimal(math.pi)+difference))*100
    else:
        ACCURACY = Decimal(Decimal(math.pi)/Decimal(Decimal(math.pi)-difference))*100
    return ACCURACY
print("The accuracy was: ", accuracy(), "%")
