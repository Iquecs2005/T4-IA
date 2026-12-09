import pytest

from map import Position
from Memory import Memory
from GameAI import GameAI


def base_blocked_direction_test(dir : str, blocked_pos : Position, last_action : str):
    gameai = GameAI()
    mem = Memory(gameai)

    gameai.dir = dir
    gameai.last_action = last_action

    player_pos = Position(1, 1)
    adj_pos = player_pos.get_adjacent_positions()

    mem.save_observations(player_pos, [])

    current_tile = mem.get_pos_value(player_pos)

    assert current_tile.value == []
    assert current_tile.certain
    for pos in adj_pos:
        tile = mem.get_pos_value(pos)
        assert tile.value == []
        assert not tile.certain

    mem.save_observations(player_pos, ["blocked"])

    tile = mem.get_pos_value(blocked_pos)
    assert tile.value == ['blocked']
    assert tile.certain

    return


#===========================================================================================


def test_set_adjacent_observations():
    mem = Memory(None)
    player_pos = Position(1, 1)
    adj_pos = player_pos.get_adjacent_positions()

    mem.save_observations(player_pos, ["breeze"])

    current_tile = mem.get_pos_value(player_pos)

    assert current_tile.value == []
    assert current_tile.certain
    for pos in adj_pos:
        tile = mem.get_pos_value(pos)
        assert tile.value == ["breeze"]
        assert not tile.certain

    player_pos = Position(2, 2)
    adj_pos = player_pos.get_adjacent_positions()

    mem.save_observations(player_pos, [])

    current_tile = mem.get_pos_value(player_pos)

    assert current_tile.value == []
    assert current_tile.certain
    for pos in adj_pos:
        tile = mem.get_pos_value(pos)
        assert tile.value == []
        assert not tile.certain

    player_pos = Position(2, 0)
    adj_pos = player_pos.get_adjacent_positions()

    mem.save_observations(player_pos, [])

    current_tile = mem.get_pos_value(player_pos)

    assert current_tile.value == []
    assert current_tile.certain
    for pos in adj_pos:
        tile = mem.get_pos_value(pos)
        assert tile.value == []
        assert not tile.certain

    player_pos = Position(1, 1)
    adj_pos = player_pos.get_adjacent_positions()

    mem.save_observations(player_pos, ["breeze"])

    current_tile = mem.get_pos_value(player_pos)

    assert current_tile.value == []
    assert current_tile.certain
    for pos in adj_pos:
        tile = mem.get_pos_value(pos)
        if pos != Position(0, 1):
            assert tile.value == []
            assert not tile.certain
        else:
            assert tile.value == ["breeze"]
            assert tile.certain

    return


def test_blocked_north():
    base_blocked_direction_test("north", Position(1, 0), "andar")
    return


def test_blocked_south():
    base_blocked_direction_test("south", Position(1, 2), "andar")
    return


def test_blocked_east():
    base_blocked_direction_test("east", Position(2, 1), "andar")
    return


def test_blocked_west():
    base_blocked_direction_test("west", Position(0, 1), "andar")
    return


def test_blocked_reverse_north():
    base_blocked_direction_test("north", Position(1, 2), "andar_re")
    return


def test_blocked_reverse_south():
    base_blocked_direction_test("south", Position(1, 0), "andar_re")
    return


def test_blocked_reverse_east():
    base_blocked_direction_test("east", Position(0, 1), "andar_re")
    return


def test_blocked_reverse_west():
    base_blocked_direction_test("west", Position(2, 1), "andar_re")
    return


def test_volatile_memory_steps():
    gameai = GameAI()

    gameai.action_count = 0
    
    mem = Memory(gameai)

    player_pos = Position(1, 1)
    random_pos = Position(5, 5)

    mem.save_observations(player_pos, ["steps"])
    tile = mem.get_pos_value(player_pos)

    while gameai.action_count < 10:
        assert tile.get_value() == ["steps"]
        assert tile.certain

        gameai.action_count += 1
        mem.save_observations(random_pos, [])

    assert tile.get_value() == []
    assert tile.certain

    return


def test_volatile_memory_enemy():
    gameai = GameAI()

    gameai.action_count = 0
    gameai.dir = "south"
    
    mem = Memory(gameai)

    player_pos = Position(1, 1)
    enemy_pos = Position(1, 6)
    random_pos = Position(10, 10)

    mem.save_observations(player_pos, ["enemy#5"])
    tile = mem.get_pos_value(enemy_pos)

    while gameai.action_count < 10:
        assert tile.volatile == ["enemy"]
        assert tile.value == None
        assert not tile.certain

        gameai.action_count += 1
        mem.save_observations(random_pos, [])

    assert tile.get_value() == []
    assert not tile.certain

    return


def test_volatile_memory_enemy_information():
    gameai = GameAI()

    gameai.action_count = 0
    gameai.dir = "south"
    
    mem = Memory(gameai)

    player_pos = Position(1, 1)
    enemy_pos = Position(1, 6)
    random_pos = Position(2, 6)

    mem.save_observations(player_pos, ["enemy#5"])
    mem.save_observations(random_pos, [])
    tile = mem.get_pos_value(enemy_pos)

    while gameai.action_count < 10:
        assert tile.volatile == ["enemy"]
        assert tile.value == []
        assert not tile.certain

        gameai.action_count += 1
        mem.save_observations(random_pos, [])

    assert tile.get_value() == []
    assert not tile.certain

    return