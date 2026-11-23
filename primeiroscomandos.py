
print ('Olá, mundo!')

print (48 / 4)

nome = input('Qual o seu nome?')
idade = input('Qual a sua idade?')
peso = input('Qual a seu peso?')

print (nome, idade, peso) 


# -------------- DESAFIO 01 --------------------

nomeUsuario = input('Digite seu nome: ')
print('Seja bem vindo(a) ao nosso programa,', nomeUsuario + '!')

# -------------- DESAFIO 02 --------------------

diaNasc = input('Digite o dia que você nasceu: ')
mesNasc = input('Digite o mês que você nasceu: ')
anoNasc = input('Digite o ano em que você nasceu: ')

print('Você nasceu dia', diaNasc, 'do mês de', mesNasc, 'do ano de', anoNasc+'?')

# ----------------- DESAFIO 03 -----------------

numero01 = int(input('Digite o primeiro número da soma: '))
numero02 = int(input('Digite o segundo número da soma: '))



print(numero01, '+', numero02, '=', numero01 + numero02)
# print('A soma entre', numero01, 'e', numero02, 'vale', numero01 + numero02)
print('A soma entre {} e {} vale {}'.format(numero01, numero02, numero01 + numero02))
