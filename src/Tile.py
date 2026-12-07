class Tile():
    def __init__(self, x, y, certain, value):
        self.x = x
        self.y = y
        self.certain = certain
        self.value = value
        pass


    def is_certain(self):
        return self.certain


    def get_value(self):
        return self.value


    def to_str(self) -> str:
        tile_str = ""

        if self.value == []:
            tile_str += "."
        else:
            tile_str += self.value[0]

        if self.certain:
            tile_str += " "
        else:
            tile_str += "?"

        tile_str += ""

        return tile_str


    def update_local_obs(self, value):
        self.value = value
        self.certain = True
        return

    def update_adjecent_obs(self, value):
        if self.certain:
            return

        new_value = []
        for i in value:
            if i in self.value:
                new_value.append(i)

        self.value = new_value
        return