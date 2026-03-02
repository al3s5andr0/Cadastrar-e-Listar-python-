ficha = dict()
lista = list()
msg = 'BEM VINDO'
msg2 = 'Sistema de Cadastro e Listagem de Nomes'


def bemvindo():
    tamanho = len(msg2)
    print('-=' * (tamanho-10))
    print(f'|{'':>25}{msg}{'|':>24}')
    print(f'|{'':>10}{msg2}{'|':>9}')
    print('-=' * (tamanho-10))


def menu():
    while True:
        try:
            print()
            print(f'{"":>7}MENU')
            print('_'*18)
            msg1 = int(input(f'{"":>2}1 - CADASTRAR\n'
                             f'{"":>2}2 - LISTAR\n'
                             f'{"":>2}3 - SAIR\n>>>'))

        except:
            print('\033[0:31m Erro: valor inserido não aceitavel \033[m')
        else:
            if msg1 == 1:
                cadastro()
                break
            elif msg1 == 2:
                listagem()
                break
            elif msg1 == 3:
                print()
                print('\033[0:33m...Encerrando programa')
                print(f'{"":>8}BYE...\033[m')
                break

def cadastro():
    global lista, arquivo
    while True:
        try:
            ficha['Nome'] = str(input('Digite o nome: ').title())
            ficha['Idade'] = int(input('Digite a idade: '))

        except:
            print(f'\033[0:31mErro de digitação tente novamente:\033[m')
        else:
            print()
            print('\033[0:33mCadastro Realizado...\033[m')

            with open("Cadastro.txt", "a") as arquivo: #modo "a" modo append, acrescentar inf
                arquivo.write(f"{'':<3}{ficha['Nome']:<45}{"":>1}{ficha['Idade']:>3}\n")
                #arquivo.escreva para escrever as informações acima no arquivo aberto como append
        finally:
            lista.append(ficha.copy())
            ficha.clear()
            menu()
            break


def listagem():
    global lista
    try:
        print('\033[1:37m__\033[m' * 30)
        print(f'{'':>26}\033[1:30:43m LISTAGEM \033[m')
        print(f'\033[1:32m{'':<13}{"Nome"} {'':>31}{"Idade"}\033[m')
        #com abrir
        with open("Cadastro.txt", "r") as arquivo: #abrindo no modo "read" somente leitura
            print(arquivo.read())#arquivo.ler = read

    except FileNotFoundError:
        print()
        print('\033[0:37m...........lista vazia :(\033[m')

    finally:
        print('\033[1:37m__\033[m' * 30)
        menu()





#listagem antiga
#for i, v in enumerate(lista):
         #   print(f'\033[0:28m{'':<3}{v['Nome']} {'':>15}{v['Idade']}\033[m')
        #print('\033[1:37m__\033[m' * 30)