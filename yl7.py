# yl7
# Kirjuta programm, mis ütleb, 
# kas kasutaja poolt etteantud täisarv on paarisarv või mitte. (paarisarvu mõiste - odd/even)

number = int(input("Sisesta täisarv: "))
if number % 2 == 0:
    print(f"{number} on paarisarv.")
else:
    print(f"{number} ei ole paarisarv.")