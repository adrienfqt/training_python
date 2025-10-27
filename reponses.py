## EXAM 0
def longueur_dernier_mot(s: str) -> int:
    s = s.strip()
    mots = s.split()
    return len(mots[-1]) if mots else 0

print(longueur_dernier_mot("Hello World"))
print(longueur_dernier_mot(" Envole-moi vers la lune "))
print(longueur_dernier_mot("Luffy est toujours Joyboy"))

## EXAM 1

def plus_long_palindrome(s: str) -> str:
    def etendre_autour_du_centre(gauche: int, droite: int) -> str:
        while gauche >= 0 and droite < len(s) and s[gauche] == s[droite]:
            gauche -= 1
            droite += 1
        return s[gauche + 1:droite]

    if len(s) < 2:
        return s

    plus_long = ""

    for i in range(len(s)):
        palindrome1 = etendre_autour_du_centre(i, i)
        palindrome2 = etendre_autour_du_centre(i, i + 1)

        if len(palindrome1) > len(plus_long):
            plus_long = palindrome1
        if len(palindrome2) > len(plus_long):
            plus_long = palindrome2

    return plus_long


# --- Exemples de test ---
print(plus_long_palindrome("babad"))
print(plus_long_palindrome("cbbd"))


## EXAM 2

def score_de_chaine(s: str) -> int:
    score = 0
    for i in range(len(s) - 1):
        score += abs(ord(s[i]) - ord(s[i + 1]))
    return score


# --- Exemples de test ---
print(score_de_chaine("hello"))
print(score_de_chaine("zaz"))

## EXAM 3

def romain_vers_entier(s: str) -> int:
    valeurs = {
        'I': 1,
        'V': 5,
        'X': 10,
        'L': 50,
        'C': 100,
        'D': 500,
        'M': 1000
    }

    total = 0

    for i in range(len(s) - 1):
        if valeurs[s[i]] < valeurs[s[i + 1]]:
            total -= valeurs[s[i]]
        else:
            total += valeurs[s[i]]

    total += valeurs[s[-1]]
    return total


# --- Exemples de test ---
print(romain_vers_entier("III"))
print(romain_vers_entier("LVIII"))
print(romain_vers_entier("MCMXCIV"))

## EXAM 4

def plus_un(chiffres: list[int]) -> list[int]:
    i = len(chiffres) - 1

    while i >= 0:
        if chiffres[i] < 9:
            chiffres[i] += 1
            return chiffres
        chiffres[i] = 0
        i -= 1
    return [1] + chiffres


# --- Exemples de test ---
print(plus_un([1, 2, 3]))
print(plus_un([4, 3, 2, 1]))
print(plus_un([9]))
print(plus_un([9, 9, 9]))

## EXAM 5

def nombres_divisibles():
    resultat = []
    for x in range(1500, 2701):
        if x % 7 == 0 and x % 5 == 0:
            resultat.append(x)
    return resultat


# --- Exemple de test ---
print(nombres_divisibles())

## EXAM 6

def convertir_temperature():
    temp = input("Saisissez la température que vous souhaitez convertir (ex: 45F, 102C) : ")

    valeur = float(temp[:-1])
    unite = temp[-1].upper()

    if unite == "C":
        resultat = (valeur * 9/5) + 32
        print(f"La température en Fahrenheit est de {resultat:.1f} degrés.")
    elif unite == "F":
        resultat = (valeur - 32) * 5/9
        print(f"La température en Celsius est de {resultat:.1f} degrés.")
    else:
        print("Unité non reconnue. Veuillez terminer par 'C' ou 'F'.")

# --- Exemple de test ---
convertir_temperature()

## EXAM 7

def compter_pairs_impairs(numbers):
    pairs = 0
    impairs = 0

    for n in numbers:
        if n % 2 == 0:
            pairs += 1
        else:
            impairs += 1

    print(f"Nombre de nombres pairs : {pairs}")
    print(f"Nombre de nombres impairs : {impairs}")


# --- Exemple de test ---
numbers = (1, 2, 3, 4, 5, 6, 7, 8, 9)
compter_pairs_impairs(numbers)

## EXAM 8

def fizzbuzz():
    for i in range(1, 51):
        if i % 3 == 0 and i % 5 == 0:
            print("fizzbuzz")
        elif i % 3 == 0:
            print("fizz")
        elif i % 5 == 0:
            print("buzz")
        else:
            print(i)


# --- exemple de test ---
fizzbuzz()



