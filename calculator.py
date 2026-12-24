from decimal import Decimal, getcontext
getcontext().prec = 100
def dig_check(char):
    for digit in ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]:
        if char == digit:
            return True
def excecute_opr(a, b, opr):
    operations = dict({"+": a + b, "-": a - b, "*": a * b, "/": a / b, "^": a ** b, "%": a % b, "//": a // b, "r": b ** (1 / a)})
    return operations[opr]
def isParsed(charPos, parsedPos):
    for p in parsedPos:
        if charPos == p:
            return True
def parse_input(inputStr):
    parsedStr = []
    parsedPos = []
    for charPos in range(0, len(inputStr)):
        if isParsed(charPos, parsedPos):
            pass
        else:
            if dig_check(inputStr[charPos]):
                numDigits = []
                numDecimals = []
                decimalPoint = False
                for nextCharPos in range(charPos, len(inputStr)):
                    if dig_check(inputStr[nextCharPos]):
                        parsedPos.append(nextCharPos)
                        if decimalPoint:
                            numDecimals.append(inputStr[nextCharPos])
                        else:
                            numDigits.append(inputStr[nextCharPos])
                    elif inputStr[nextCharPos] == ".":
                        parsedPos.append(nextCharPos)
                        decimalPoint = True
                    else:
                        break
                        inputStr.pop()
                num = Decimal(0)
                for digitPos in range(0, len(numDigits)):
                    num += Decimal(numDigits[digitPos]) * 10**((len(numDigits)-1)-digitPos)
                for decimalPos in range(0, len(numDecimals)):
                    num += Decimal(numDecimals[decimalPos]) / 10**(decimalPos+1)
                parsedStr.append(round(num, len(numDecimals)))
            else:
                parsedPos.append(charPos)
                if dig_check(inputStr[charPos+1]):
                    parsedStr.append(inputStr[charPos])
                else:
                    parsedPos.append(charPos+1)
                    parsedStr.append(inputStr[charPos]+inputStr[charPos+1])
    return parsedStr
def evaluate(parsedStr):
    print(parsedStr)
    while True:
        if len(parsedStr) == 1:
            break
        else:
            parsedStr[0] = excecute_opr(parsedStr[0], parsedStr[2], parsedStr[1])
            parsedStr.pop(1)
            parsedStr.pop(1)
    return parsedStr[0]
def order(parsedStr):
    for n in range(len(parsedStr)):
        pass
parsedStr = parse_input(str(input()))
print(evaluate(parsedStr))