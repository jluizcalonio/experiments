# https://www.learnpython.org/en/Dictionaries
# Uso básico
personbook = {}
personbook['John'] = 1930
personbook['Jackal'] = 2000
personbook['Hadrianwall'] = 213
print(personbook)
# Alternativa
personbook = {
    'John' : 1930,
    'Jackal' : 2000,
    'Hadrianwall' : 213
}
print(personbook)

# Iterating
personbook = {'John' : 1930, 'Jackal' : 2000, 'Hadrianwall' : 213}
for name, dateofbirth in personbook.items():
    print(f'Date of birth of {name} is {dateofbirth}')

# Deletando entradas em um dicionário
del personbook['John']
# alternativa:
# personbook.pop('John')

personbook['Julius'] = 120
print(personbook)

# A better overview: https://datagy.io/python-dictionary/
juliuscesar = {
    'Name': 'Julius Cesar Augustus',
    'Age': 49,
    'Location': 'Rome',
    'Family': 'Julii',
    'Profession': 'General',
    'Traits': ['Audacious', 'Brave', 'Intelligent'],
    'Best friends': ['Marcus Antonius', 'Pompeus', 'Brutus']
}

juliuscesar = {
    'Name': 'Julius Cesar Augustus',
    'Age': 49,
    'Location': 'Rome',
    'Family': 'Julii',
    'Profession': 'General',
    'Traits': 'Audacious, brave and intelligent', # Decidi retirar as listas daqui pra output de entrada esteticamente melhor
    'Best friends': 'Marcus Antonius, Pompeus, Brutus' # Idem aqui
}
print(juliuscesar)
print('PERSON DATABASE')
for category, value in juliuscesar.items():
    print(f'{category}: {value}')
print('=' * 30)
# Como acessar um item em um dicionário:
print(juliuscesar['Name'])
