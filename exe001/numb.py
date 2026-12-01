dig = input('Digite o que quiser aqui: ')

print('O valor digitado é: {}'.format(dig))

print('O tipo primitivo do valor digitado é: {}'.format(type(dig)))

print('Esse valor é alfabetico? {}'.format(dig.isalpha()))

print('Esse valor é númerico? {}'.format(dig.isnum()))

print('Esse valor é alfanúmerico? {}'.format(dig.isalnum()))

print('Esse valor está em minusculas? {}'.format(dig.islower()))

print('Esse valor está em minusculas? {}'.format(dig.isupper()))

print('Esse valor está captalizado? {}'.format(dig.istitle()))