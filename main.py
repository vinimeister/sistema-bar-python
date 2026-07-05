comanda = []
total_conta = 0

cardapio = [
    ['X-Burguer', 15.00],
    ['Batata frita', 10.00],
    ['batata frita com Bacon', 15.00],
    ['Tira gosto de calabresa', 13.00]
]

cardapio_bebidas = [
    ['Coca-Cola lata', 7.00],
    ['Água mineral', 2.50],
    ['Chopp Pilsen 350ML', 12.00],
    ['Litrão Original', 20.00],
    ['Suco lata', 3.50],
    ['Caipirinha', 12.00]
]

while True:

    print('= Sistema de bar =')
    print('[1] Cardápio')
    print('[2] Cardápio de Bebidas')
    print('[3] comanda')
    print('[4] pagamento')
    print('[0] sair')

    opcao = int(input('Escolha uma das opções [1/2/3/4/0]: '))

    if opcao == 1:

        print('= Cardápio de comidas =')
        for i, item in enumerate(cardapio):
            print(f'{i+1} - {item[0]} - R${item[1]:.2f}')
        escolha = int(input('Digite o número do item: '))
        quantidade = int(input('A Quantidadde: '))
        item_escolhido = cardapio[escolha - 1]
        comanda.append([item_escolhido[0], quantidade, item_escolhido[1]])
        total_conta += quantidade * item_escolhido[1]
        print(f'{item_escolhido} adicionado com sucesso!')
    elif opcao ==2:

        print('= Cardápio de bebidas =')
        for i, item in enumerate(cardapio_bebidas):
            print(f'{i+1} - {item[0]} - R${item[1]:.2f}')
        escolha = int(input('Digite o número do item: '))
        quantidade = int(input('A Quantidadde: '))
        item_escolhido = cardapio_bebidas[escolha - 1]
        comanda.append([item_escolhido[0], quantidade, item_escolhido[1]])
        total_conta += quantidade * item_escolhido[1]
        print(f"{item_escolhido[0]} adicionado com sucesso!")

    elif opcao == 3:

        print('= Minha Comanda = ')
        if len(comanda) == 0:
            print('Sua comanda está vazia')
        else:
            for i, item in enumerate(comanda):
                nome = item[0]
                qntd = item[1]
                preco = item[2]
                subtotal = qntd * preco
                print(f'{i + 1} - {nome} x {qntd} = R$ {subtotal:.2f}')
        print(f'\nTOTAL DA CONTA: R$ {total_conta:.2f}')
        print('[1] Voltar ao menu')
        print('[2] Remover item')
        sub_opcao = input('Escolha: ')
        if sub_opcao == '2':
            if len(comanda) == 0:
                print('Comanda vazia!')
            else:
                remover = int(input('Digite o número do item que deseja remover: '))
                if 1 <= remover <= len(comanda):
                    item_removido = comanda.pop(remover - 1)
                    total_conta -= item_removido[1] * item_removido[2]
                    print(f'{item_removido[0]} removido com sucesso!')
                else:
                 print('Número inválido!')

    elif opcao == 4:
        print('Qual a forma de pagamento?')
        print('1- Dinheiro')
        print('2- Cartão')
        pagamento = int(input('1/2: '))
        if pagamento == 1:
            print(f' valor a ser pago {total_conta}')
            break
        if pagamento == 2:
            print('Parcelado ou À vista?')
            print('1 - À vista')
            print('2 - 2x')
            print('3 - 3x')
            print('4 - 4x')
            print('5 - 5x')
            print('6 - 6x')
            print('7 - 7x')
            print('8 - 8x')
            print('9 - 9x')
            print('10 - 10x')
            print('11 - 11')
            print('12 - 12x')
            pagamento = int(input('À vista ou parcelado?: '))
            print('Obrigado por frequentar nosso bar! :)')
            if pagamento == 1:
                print(f'valor a ser pago R${total_conta}')
                print('Obrigado por frequentar nosso bar! :)')
                break

            elif pagamento == 2:
                parcela = total_conta / 2
                print(f'total da conta é {total_conta}')
                print(f'você pagará 2x de {parcela}')
                print('Obrigado por frequentar nosso bar! :) ')
                break
            elif pagamento == 3:
                parcela = total_conta / 3
                print(f'total da conta é {total_conta}')
                print(f'você pagará 3x de {parcela}')
                print('Obrigado por frequentar nosso bar! :) ')
                break
            elif pagamento == 4:
                parcela = total_conta / 4
                print(f'total da conta é {total_conta}')
                print(f'você pagará 4x de {parcela}')
                print('Obrigado por frequentar nosso bar! :) ')
                break
            elif pagamento == 5:
                parcela = total_conta / 5
                print(f'total da conta é {total_conta}')
                print(f'você pagará 5x de {parcela}')
                print('Obrigado por frequentar nosso bar! :) ')
                break
            elif pagamento == 6:
                parcela = total_conta / 6
                print(f'você pagará 6x de {parcela}')
                print('Obrigado por frequentar nosso bar! :) ')
                break
            elif pagamento == 7:
                parcela = total_conta/ 7
                print(f'total da conta é {total_conta}')
                print(f'você pagará 7x de {parcela}')
                print('Obrigado por frequentar nosso bar! :) ')
                break
            elif pagamento == 8:
                x = total_conta + (total_conta * 20 / 100)
                parcela = x / 8
                print(f'total da conta é {total_conta}')
                print(f'você pagará 20% de juros R${x}')
                print(f'você pagará 8x de {parcela}')
                print('Obrigado por frequentar nosso bar! :) ')
                break
            elif pagamento == 9:
                x = total_conta + (total_conta * 20 / 100)
                parcela = x / 9
                print(f'total da conta é {total_conta}')
                print(f'você pagará 20% de juros R${x}')
                print(f'você pagará 9x de {parcela}')
                print('Obrigado por frequentar nosso bar! :) ')
                break
            elif pagamento == 10:
                x = total_conta + (total_conta * 20 / 100)
                parcela = x / 10
                print(f'total da conta é {total_conta}')
                print(f'você pagará 20% de juros R${x}')
                print(f'você pagará 10x de {parcela}')
                print('Obrigado por frequentar nosso bar! :) ')
                break
            elif pagamento == 11:
                x = total_conta + (total_conta * 20 / 100)
                parcela = x / 11
                print(f'total da conta é {total_conta}')
                print(f'você pagará 20% de juros R${x}')
                print(f'você pagará 11x de {parcela}')
                print('Obrigado por frequentar nosso bar! :) ')
                break
            elif pagamento == 12:
                x = total_conta + (total_conta * 20 / 100)
                parcela = x / 12
                print(f'total da conta é {total_conta}')
                print(f'você pagará 20% de juros R${x}')
                print(f'você pagará 12x de {parcela}')
                print('Obrigado por frequentar nosso bar! :) ')
                break

    elif opcao == 0:
        break