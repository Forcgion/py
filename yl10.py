# yl10
# Kirjuta programm, mis küsib kasutajalt nime, 
# tervitab teda nimepidi, küsib kasutajalt elukoha, kui elukoht on Saaremaa, 
# siis väljastab mingi kommentaari, küsib kasutajalt vanuse, 
# kui vanus on väiksem kui 18, siis ütleb, 
# et kasutaja on liiga noor, et autot juhtida, kui vanus on 18, 
# siis õnnitleb täisealiseks saamise puhul, 
# kui kasutaja on vanem kui 18, siis ütleb, et kasutaja võib autot juhtida. 
# (sõne - string)

name = input("Siseta oma nimi:")
print('Tere', name)

age = int(input("Sisesta oma vanus:"))
print(age, "aastat vana")

if age <18:
  print("Oled liiga noor, et autot juhtida.")

elif age > 18:
  print("Võid autod juhtida.")

location = input("Siesta oma elukoht:")
print("elab", location)

if location == "Saaremaal, Kuressaares":
  print("Ilus koht")