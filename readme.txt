Este é um programa básico para listagem e cadastros em python.

O arquivo principal é o "Cadastrar_Listar_sys"
Este arquivo principal carrega o módulo "Cadastrar_e_listar" para importar os métodos "benvindo()" e "menu()" e executar esta aplicação de dentro do arquivo principal.


Descrição dos métodos:

def bemvindo() ==> Método que cria a mensagem inicial do programa

def menu() ==> Método para listar as opções do menu principal e capturar input do usuário, 1- cadastro, 2- listagem, 3-sair

def cadastro() ==> Este método utiliza-se de uma lista e um dicionário para registrar os nomes salvando em um vetor (lista) e criando um documento .txt no modo "a" (append) para criar um documento caso não exista o arquivo "Cadastro.txt" anteriormente criado

def listagem() ==> Método abre o arquivo "Cadastro.txt" para ler os nomes registrados, caso o programa não encontre o arquivo "Cadastro.txt" ele retorna com uma saída informando de que o programa não possui uma lista criada