print("Loop com break:")
for numero in range(1,11):
    if numero == 5:
        break
    else:
        print(numero)

print("Loop com continue:")
for numero in range(1,11):
    if numero == 5:
        continue
    else:
        print(numero)