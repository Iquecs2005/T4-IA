from Tile import Tile

MAP_WIDTH = 59 
MAP_HEIGHT = 34 

class Memory():
    _map_grid = []
    _game_ai = None


    def __init__(self, game_ai):
        self._game_ai = game_ai
        self.initialize_map_grid()
        pass


    def set_player_pos(self, x, y):
        self._set_pos_value(x, y, True, [], False)
        pass

    def save_observations(self, player_pos, observations):
        local_obs = self._local_observation(observations)
        adjacent_obs = self._adjecent_observation(observations)

        self._set_pos_value(player_pos.x, player_pos.y, True, local_obs, False)

        adjacent_list = self._game_ai.GetObservableAdjacentPositions(player_pos)
        for adjacent in adjacent_list:
            self._set_pos_value(adjacent.x, adjacent.y, False, adjacent_obs, True)

        return


    def initialize_map_grid(self):
        self._map_grid = []
        for _ in range(MAP_HEIGHT + 1):
            self._map_grid.append([None] * MAP_WIDTH)
        return


    def print_memory(self):
        print("Memory:")
        print()
        for y in range(MAP_HEIGHT):
            for x in range(MAP_WIDTH):
                tile_value = self.get_pos_value(x, y)
                if tile_value == None:
                    print("_ ", end=" ")
                else:
                    print(tile_value.to_str(), end=" ")
            print()
        print()
        return


    def get_pos_value(self, x, y):
        return self._map_grid[y][x]


    def _set_pos_value(self, x : int, y : int, certain : bool, value : list, adjacent : bool):
        tile_value = self._map_grid[y][x]

        if tile_value == None:
            self._map_grid[y][x] = Tile(x, y, certain, value)
        elif not adjacent:
            tile_value.update_local_obs(value)
        else:
            tile_value.update_adjecent_obs(value)
        
        return


    def _local_observation(self, observations):
        local_obs = []

        for i in observations:
            if i in ["redLight", "blueLight", "greenLight", "weakLight"]:
                local_obs.append(i)

        return local_obs


    def _adjecent_observation(self, observations):
        adjecent_obs = []

        for i in observations:
            if i in ["breeze", "flash"]:
                adjecent_obs.append(i)

        return adjecent_obs
