from datetime import datetime , timedelta
import os
os.system('cls')
# from dateutil.relativedelta import relativedelta
try:
    escolha_investimento = input('Escolha o tipo de investimento [CDB] ou [LCI]: ').upper()
    if escolha_investimento not in ['CDB', 'LCI']:
        print('Digite apenas CDB ou LCI')
        raise ValueError
    valor_capital = float(input('Digite o valor do capital: '))
    taxa_juros = float(input('Digite a taxa de juros mensal (em %): '))
    meses = int(input('Digite o número de meses: '))

    montante_final = valor_capital * (1 + taxa_juros / 100) ** meses

    input('Pressione Enter para calcular o montante... ')

    data_aplicacao = datetime.now()
    data_vencimento = data_aplicacao + timedelta(meses * 30)
# data_vencimento = data_aplicacao + relativedelta(months=meses)

    print('\n--- Resultado ---')
    print(f'Tipo de investimento: {escolha_investimento}')
    print(f'Data da aplicação: {data_aplicacao.strftime("%d/%m/%Y")}')
    print(f'Data de vencimento: {data_vencimento.strftime("%d/%m/%Y")}')
    print(f'Montante final: R$ {montante_final:.2f}')
    
except ValueError:
    print('Entrada Invalida')
    print('Insira valores numericos para o capital, taxa de juros e meses.')
    input('Pressione ENTER para sair...')