import random

palabras = ["puto", "tonto", "imbecil", "subnormal", "capullo", "idiota", "estupido", "cretino","marico", "marica", "mariconazo", "mariconcete", "mariconete"]
secreto = random.choice(palabras)
secreto = secreto.lower()
adivina = set()
intentos = 6

while intentos > 0:
    muestra = " ".join(c if c in adivina else "_" for c in secreto)
    print("Palabra:", muestra)

    if all(c in adivina for c in secreto):
        print("Ganaste", secreto)
        break

    print("Intentos:", intentos)
    s = input("Una letra: ").strip()

    if len(s) > 1:
        if s == secreto:
            print("Ganaste", secreto)
            break
        intentos -= 1
        print("No es la palabra.")
        continue

    letra = s
    if not letra.isalpha():
        print("solo letras", secreto)
        continue
    if letra in adivina:
        print("Ya probaste esa letra", secreto)
        continue

    if letra in secreto:
        adivina.add(letra)
        print("sipi")
    else:
        intentos -= 1
        print("nopie")  

if intentos == 0:
    print("que tonto", secreto)


