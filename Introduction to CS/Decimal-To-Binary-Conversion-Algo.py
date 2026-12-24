#global variables
x = float(input("Convert to binary: "))
p = 0
is_neg = False
result = ""

#Negative handler
if x < 0:
  is_neg = True
  x = abs(x)

#back to the whole number
while ((2**p) * x)%1 !=0:
  p += 1
num = int((2**p)*x)

#conversion
while num > 0:
  result = str(num%2) + result
  num = num // 2

#decimal point placement
if p > 0:
  result = result.zfill(p + 1)
  result = result[:-p] + "." + result[-p:]

#negative sign
if is_neg:
  result = "-" + result

print(result)
