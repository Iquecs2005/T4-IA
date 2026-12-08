from map import ( 
                  map_width,
                  map_height, 
                  Position
                )

def test_get_adjacent_positions():
    positions = Position(5, 5).get_adjacent_positions()
    expected = [Position(4, 5), Position(6, 5), Position(5, 4), Position(5, 6)]

    assert len(positions) == len(expected)
    for i in expected:
        assert i in positions

    positions = Position(0, 5).get_adjacent_positions()
    expected = [Position(1, 5), Position(0, 4), Position(0, 6)]
    
    assert len(positions) == len(expected)
    for i in expected:
        assert i in positions

    positions = Position(5, 0).get_adjacent_positions()
    expected = [Position(4, 0), Position(6, 0), Position(5, 1)]
    
    assert len(positions) == len(expected)
    for i in expected:
        assert i in positions

    positions = Position(0, 0).get_adjacent_positions()
    expected = [Position(1, 0), Position(0, 1)]
    
    assert len(positions) == len(expected)
    for i in expected:
        assert i in positions

    positions = Position(map_width-1, map_height-1).get_adjacent_positions()
    expected = [Position(map_width - 2, map_height - 1), Position(map_width - 1, map_height - 2)]
    
    assert len(positions) == len(expected)
    for i in expected:
        assert i in positions

    return