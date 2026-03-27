a = 0
b = 0

for i in range(5):
    voto = input("Vota por A o B: ")

    if voto == "A":
        a = a + 1
    elif voto == "B":
        b = b + 1

print("Votos A:", a)
print("Votos B:", b)
