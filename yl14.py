# yl14
# Kirjuta programm, mis küsib kasutajalt 
# failinime kujul “failinimi.ext” 
# (ext - extension - faili laiend) ja prindib välja laiendi (“ext”). (str.split)

fail_name = input('Sisesta faili nimi: ')

parts = fail_name.split('.')

extension = parts[-1]

print('Faili laiend on: ' + extension)