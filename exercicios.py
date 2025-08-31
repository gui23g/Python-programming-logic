# variaveis / variables

name = "Thais"
life = 100
inventory_damage = []
is_alive = True
weapons =  {"dagger": 2, "sword": 5, "axe": 10}
position = 0

# funcoes / functions

# A primeira função é simples, apenas imprime os dados do jogador, como o nome e a vida.
# The first function is simple, it just prints the player's data, such as name and life.
def show_player():
    return

# A segunda função verifica se o jogador está vivo ou morto, com base na vida do jogador, então caso a vida seja menor ou igual a 0, a varíavel is_alive é alterada para False.
# The second function checks if the player is alive or dead, based on the player's life, so if the life is less than or equal to 0, the variable is_alive is changed to False.
def check_is_alive(new_life):
    return

# Na terceira função, preencha a varíavel iventory_damage com os valores do dicionário weapons.
# In the third function, fill the iventory_damage variable with the values from the weapons
def fill_inventory():
    return

# A quarta função deve receber um parâmetro "action" e você deve alterar a posição do jogador. Primeira restrição: O jogador precisa estar vivo, segunda restrição: caso o parâmetro seja left, a posição deve diminuir 1, caso seja right, a posição deve aumentar 1.
# The fourth function must receive a parameter "action" and you must change the player's position. First restriction: The player needs to be alive, second restriction: if the parameter is left, the position must decrease by 1, if it is right, the position must increase by 1.
def move_player(action):
    return

# A quinta função deve receber um parâmetro "weapon" e você deve informar o dano do jogador com base na arma escolhida e na função: dano da arma + soma dos danos do inventário. Restrição 1: O jogador precisa estar vivo. Restrição 2: O parâmetro "weapon" é um número inteiro que representa a posição da arma no inventário, caso esteja fora do intervalo, retorne 0.
# The fifth function must receive a parameter "weapon" and you must inform the player's damage based on the chosen weapon and the function: weapon damage + sum of inventory damages. Restriction 1: The player needs to be alive. Restriction 2: The "weapon" parameter is an integer that represents the position of the weapon in the inventory, if it is out of range, return 0.
def player_damage(weapon):
    return

# Por fim, a ultima função recebe uma lista de armas encontradas em um báu. A função deve retornar a lista de armas com os valores atualizados, ou seja, caso a arma já exista no inventário, ela não deve ser adicionada novamente.
# Finally, the last function receives a list of weapons found in a chest. The function must return the list of weapons with updated values, that is, if the weapon already exists in the inventory, it should not be added again.
def add_weapons(new_weapons):
    return

# Para testar as funções, basta executar o arquivo teste.py
# To test the functions, just run the file teste.py

