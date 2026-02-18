# yl12
# Anna muutuja väärtuseks list kolmest oma lemmik puuviljast ja väljasta see
# Väljasta listi esimene väärtus
# Lisa listi lõppu uus puuvili
# Väljasta listi viimane väärtus
# Muuda ühe elemendi väärtust ja väljasta kogu list
# Kontrolli kas väärtus (näiteks õun) eksisteerib listis
# Väljasta listi pikkus
# Eemalda listist element ja väljasta kogu list
# Muuda listi järjekord vastupidiseks
# Sorteeri list ja väljasta
# (jada, list, listi element, listi meetodid)
# https://www.w3schools.com/python/python_lists.asp

fruits = ["avocado", "orange", "cherry"]
print(fruits[0])

fruits.append("apple")
print(fruits)

print(len(fruits))
print(fruits[len(fruits)-1])
print(fruits[-1])

fruits[1] = "fish"
print(fruits)

if "apple" in fruits:
  print("Yes 'apple' is in fruits")

print(len(fruits))

fruits.remove("fish")
print(fruits)

fruits.sort(reverse= True)
print(fruits)