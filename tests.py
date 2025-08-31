import exercicios as main
import io
import sys


def test_show_player():
    print("\n🔹 Testando show_player / Testing show_player...")

    captured_output = io.StringIO()
    sys.stdout = captured_output
    main.show_player()
    sys.stdout = sys.__stdout__

    output = captured_output.getvalue()

    print("O nome do jogador deve aparecer no print. / The player's name must appear in the print.")
    assert main.name in output, "O nome não apareceu / The name did not appear"

    print("A vida do jogador deve aparecer no print. / The player's life must appear in the print.")
    assert str(main.life) in output, "A vida não apareceu / The life did not appear"

    print("✅ show_player passou em todos os testes! / show_player passed all tests!")


def test_check_is_alive():
    print("\n🔹 Testando check_is_alive / Testing check_is_alive...")

    main.check_is_alive(100)
    print("Se a vida for maior que 0, o jogador deve estar vivo. / If life > 0, the player must be alive.")
    assert main.is_alive is True

    main.check_is_alive(0)
    print("Se a vida for igual a 0, o jogador deve estar morto. / If life == 0, the player must be dead.")
    assert main.is_alive is False

    main.check_is_alive(-10)
    print("Se a vida for menor que 0, o jogador deve estar morto. / If life < 0, the player must be dead.")
    assert main.is_alive is False

    main.check_is_alive(50)
    print("Se a vida for positiva, o jogador deve continuar vivo. / If life is positive, the player must remain alive.")
    assert main.is_alive is True

    print("✅ check_is_alive passou em todos os testes! / check_is_alive passed all tests!")


def test_fill_inventory():
    print("\n🔹 Testando fill_inventory / Testing fill_inventory...")

    main.inventory_damage.clear()
    main.fill_inventory()

    print("A lista deve ter apenas os valores de dano das armas. / The list must only contain weapon damage values.")
    assert main.inventory_damage == list(main.weapons.values())

    print("A lista deve conter apenas números inteiros. / The list must contain only integers.")
    assert all(isinstance(x, int) for x in main.inventory_damage)

    print("A soma dos danos deve ser igual à soma dos valores do dicionário weapons. / The sum of damages must equal the sum of values in the weapons dictionary.")
    assert sum(main.inventory_damage) == sum(main.weapons.values())

    main.fill_inventory()
    print("Chamadas repetidas não devem duplicar os valores. / Repeated calls should not duplicate values.")
    assert main.inventory_damage == list(main.weapons.values())

    print("✅ fill_inventory passou em todos os testes! / fill_inventory passed all tests!")


def test_move_player():
    print("\n🔹 Testando move_player / Testing move_player...")

    main.position = 0
    main.is_alive = True

    main.move_player("right")
    print("Se mover para 'right', posição deve aumentar. / Moving 'right' should increase position.")
    assert main.position == 1

    main.move_player("left")
    print("Se mover para 'left', posição deve diminuir. / Moving 'left' should decrease position.")
    assert main.position == 0

    main.is_alive = False
    pos_before = main.position
    main.move_player("right")
    print("Se jogador estiver morto, posição não deve mudar. / If player is dead, position should not change.")
    assert main.position == pos_before

    print("✅ move_player passou em todos os testes! / move_player passed all tests!")


def test_player_damage():
    print("\n🔹 Testando player_damage / Testing player_damage...")

    main.fill_inventory()
    main.is_alive = True
    total_inv = sum(main.inventory_damage)

    print("O dano deve ser igual ao dano da arma escolhida + soma do inventário. / Damage must equal weapon damage + sum of inventory.")
    dmg = main.player_damage(0)
    assert dmg == main.inventory_damage[0] + total_inv

    print("Se o índice for inválido, deve retornar 0. / If index is invalid, must return 0.")
    assert main.player_damage(999) == 0
    assert main.player_damage(-1) == 0

    main.is_alive = False
    print("Se o jogador estiver morto, deve retornar 0. / If player is dead, must return 0.")
    assert main.player_damage(0) == 0

    print("✅ player_damage passou em todos os testes! / player_damage passed all tests!")


def test_add_weapons():
    print("\n🔹 Testando add_weapons / Testing add_weapons...")

    main.weapons = {"dagger": 2, "sword": 5}
    result = main.add_weapons(["axe", "bow", "dagger"])
    print("A lista deve ter apenas os nomes das armas (sem duplicar). / The list must only contain weapon names (no duplicates).")
    assert sorted(result) == sorted(["dagger", "sword", "axe", "bow"])

    result2 = main.add_weapons(["spear"])
    print("Se adicionar arma nova, deve aparecer na lista. / Adding a new weapon must add it to the list.")
    assert "spear" in result2

    result3 = main.add_weapons([])
    print("Se lista for vazia, não deve mudar. / If list is empty, inventory should not change.")
    assert result3 == result2

    print("✅ add_weapons passou em todos os testes! / add_weapons passed all tests!")


if __name__ == "__main__":
    test_show_player()
    test_check_is_alive()
    test_fill_inventory()
    test_move_player()
    test_player_damage()
    test_add_weapons()
    print("\n🎉 Todos os testes passaram com sucesso! / All tests passed successfully!")
