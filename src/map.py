from typing import NamedTuple

map_width = 59
map_height = 34

class Position(NamedTuple):
    x: int
    y: int


    def get_adjacent_positions(self) -> list:
        positions = []

        if self.x > 0:
            positions.append(Position(self.x - 1, self.y))
        if self.x < map_width - 1:
            positions.append(Position(self.x + 1, self.y))
        if self.y > 0:
            positions.append(Position(self.x, self.y - 1))
        if self.y < map_height - 1:
            positions.append(Position(self.x, self.y + 1))
        
        return positions


    def get_position_ahead(self, dir : str):
        if dir == "north" and self.y > 0:
            return Position(self.x, self.y - 1)
        elif dir == "south" and self.y < map_height - 1:
            return Position(self.x, self.y + 1)
        elif dir == "east" and self.x < map_width - 1:
            return Position(self.x + 1, self.y)
        elif dir == "west" and self.x > 0:
            return Position(self.x - 1, self.y)
        return None


    def get_position_n_steps(self, dir : str, steps):
        ret = None

        if dir == "north":
            ret = Position(self.x, self.y - steps)
        elif dir == "east":
            ret = Position(self.x + steps, self.y)
        elif dir == "south":
            ret = Position(self.x, self.y + steps)
        elif dir == "west":
            ret = Position(self.x - steps, self.y)

        if ret.x < 0:
            ret.x = 0
        elif ret.x >= map_width:
            ret.x = map_width - 1
        if ret.y < 0:
            ret.y = 0
        elif ret.y >= map_height:
            ret.y = map_height - 1

        return ret