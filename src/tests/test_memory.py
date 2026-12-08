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


def test_blocked_north():
    base_blocked_direction_test("north", Position(1, 0), "andar")


def test_blocked_south():
    base_blocked_direction_test("south", Position(1, 2), "andar")


def test_blocked_east():
    base_blocked_direction_test("east", Position(2, 1), "andar")


def test_blocked_west():
    base_blocked_direction_test("west", Position(0, 1), "andar")


def test_blocked_reverse_north():
    base_blocked_direction_test("north", Position(1, 2), "andar_re")


def test_blocked_reverse_south():
    base_blocked_direction_test("south", Position(1, 0), "andar_re")


def test_blocked_reverse_east():
    base_blocked_direction_test("east", Position(0, 1), "andar_re")


def test_blocked_reverse_west():
    base_blocked_direction_test("west", Position(2, 1), "andar_re")
    