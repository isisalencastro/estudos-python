altura = float(input('Qual a altura da sua parede? '))

largura = float(input('Qual a largura da sua parede? '))

area = altura * largura

litrosTinta = area / 2

print('Sua parede precisa de {:.2f} litros de tinta para ser pintada por completo'.format(litrosTinta))
