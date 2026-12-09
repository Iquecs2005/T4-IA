from map import Position

class Tile():
    def __init__(self, pos : Position, certain : bool, value : list):
        self.pos = pos
        self.certain = certain
        self.value = value
        self.volatile = []
        pass


    def is_certain(self) -> bool:
        return self.certain


    def get_value(self) -> list[str]:
        if self.value == None:
            return self.volatile
        
        total = self.value + self.volatile
        return total


    def set_certain_value(self, value : list):
        self.value = value
        self.certain = True
        return


    def update_adjecent_obs(self, value : list):
        if self.certain:
            return
        if self.value == None:
            self.value = value
            return

        new_value = []
        for i in value:
            if i in self.value:
                new_value.append(i)

        self.value = new_value
        return


    def possible_observation(self, observation: str) -> bool:
        if self.value == None or observation in self.value:
            return True

        return False


    def add_volatile_observation(self, observation: str):
        self.volatile.append(observation)
        return


    def pop_volatile_memory(self):
        self.volatile.pop(0)
        return


    def to_str(self) -> str:
        tile_str = ""

        if self.value == []:
            tile_str += "."
        elif "blocked" in self.value:
            tile_str += "W"
        elif "breeze" in self.value:
            tile_str += "B"
        elif "flash" in self.value:
            tile_str += "F"
        elif "redLight" in self.value:
            tile_str += "R"
        elif "blueLight" in self.value:
            tile_str += "b"
        else:
            tile_str += self.value[0]

        if self.certain:
            tile_str += " "
        else:
            tile_str += "?"

        tile_str += ""

        return tile_str