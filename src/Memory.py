from map import map_width, map_height, Position
from Tile import Tile

VOLATILE_MEMORY_DURATION = 10

class Memory():
    _game_ai = None
    _map_grid : list[list[Tile]] = []
    _volatile_memory : list[tuple[int, Tile]] = []


    def __init__(self, game_ai):
        self._game_ai = game_ai
        self.initialize_map_grid()
        pass


    def initialize_map_grid(self):
        self._map_grid = []
        for _ in range(map_height):
            self._map_grid.append([None] * map_width)
        return


    def get_pos_value(self, pos : Position) -> Tile:
        if not (0 <= pos.y < len(self._map_grid)) or not (0 <= pos.x < len(self._map_grid[0])):
            return None
        return self._map_grid[pos.y][pos.x]


    def set_player_pos(self, x, y):
        self._set_pos_value(Position(x, y), True, [], False)
        pass


    def save_observations(self, player, observations) -> None:
        player_pos = Position(player.x, player.y)

        self._clear_volatile_memory()

        local_obs = self._local_observations(observations)
        adjacent_obs = self._adjecent_observations(observations)
        special_obs = self._special_observations(observations)
        volatile_obs = self._volatile_observations(observations)

        self._set_pos_value(player_pos, True, local_obs, False)
        self._set_adjacent_observations(player_pos, adjacent_obs)
        self._set_special_observations(player_pos, special_obs)
        self._set_volatile_observations(player_pos, volatile_obs)

        return


    def get_adjacent_tiles(self, pos: Position) -> list[Tile]:
        adjecent_memory = []
        adjacent_list = pos.get_adjacent_positions()

        for adjacent in adjacent_list:
            adjecent_memory.append(self.get_pos_value(adjacent))

        return adjecent_memory


    def print_memory(self):
        print("Memory:")
        print()
        for y in range(map_height):
            for x in range(map_width):
                pos = Position(x, y)
                tile_value = self.get_pos_value(pos)
                if tile_value == None:
                    print("_ ", end=" ")
                else:
                    print(tile_value.to_str(), end=" ")
            print()
        print()
        return


    def _set_pos_value(self, pos : Position, certain : bool, value : list, adjacent : bool):
        tile_value = self._map_grid[pos.y][pos.x]

        if tile_value == None:
            self._map_grid[pos.y][pos.x] = Tile(pos, certain, value)
            return

        if not certain and adjacent:
            tile_value.update_adjecent_obs(value)
            return
        
        tile_value.set_certain_value(value)
        
        return


    def _add_volatile_value(self, pos: Position, observation: str):
        tile_value = self.get_pos_value(pos)

        if tile_value == None:
            tile_value = Tile(pos, False, None)
            self._map_grid[pos.y][pos.x] = tile_value

        end_action = self._game_ai.action_count + VOLATILE_MEMORY_DURATION
        self._volatile_memory.append([end_action, tile_value])
        tile_value.add_volatile_observation(observation)

        return


    def _local_observations(self, observations) -> list[str]:
        local_obs = []

        for i in observations:
            if i in ["redLight", "blueLight", "greenLight", "weakLight"]:
                local_obs.append(i)

        return local_obs


    def _adjecent_observations(self, observations) -> list[str]:
        adjecent_obs = []

        for i in observations:
            if i in ["breeze", "flash"]:
                adjecent_obs.append(i)

        return adjecent_obs


    def _special_observations(self, observations) -> list[str]:
        special_obs = []

        for i in observations:
            if i in ["blocked"]:
                special_obs.append(i)

        return special_obs


    def _volatile_observations(self, observations) -> list[str]:
        volatile_obs = []

        for i in observations:
            if i in ["steps", "damage"] or i.startswith("enemy#"):
                volatile_obs.append(i)

        return volatile_obs


    def _set_adjacent_observations(self, pos: Position, observations: list[str]):
        adjacent_list = pos.get_adjacent_positions()
        adjacent_tiles = self.get_adjacent_tiles(pos)

        for tile in adjacent_tiles:
            if tile == None:
                continue
            if tile.certain:
                if tile.value != [] and tile.value[0] in observations:
                    observations.remove(tile.value[0])
                adjacent_list.remove(tile.pos)

        if observations == []:
            for adj_pos in adjacent_list:
                self._set_pos_value(adj_pos, False, [], True)
            return

        problem_list : list[list] = []
        for _ in range(len(adjacent_list)):
            problem_list.append([])

        for observation in observations:
            self._update_tiles(adjacent_list, observation, problem_list)

        for i, problem in enumerate(problem_list):
            self._set_pos_value(adjacent_list[i], False, problem, True)
        
        return


    def _set_special_observations(self, pos: Position, observations: list[str]):
        if "blocked" in observations:
            if self._game_ai.last_action not in ["andar", "andar_re"]:
                return
            
            move_dir = self._game_ai.dir
            if self._game_ai.last_action == "andar_re":
                move_dir = self._game_ai.oposite_dir()
            
            position_ahead = pos.get_position_ahead(move_dir)
            self._set_pos_value(position_ahead, True, ["blocked"], False)

        return


    def _set_volatile_observations(self, pos: Position, observations: list[str]):
        for observation in observations:
            if observation == "steps":
                self._add_volatile_value(pos, observation)
            elif observation.startswith("enemy#"):
                try:
                    steps = int(observation.replace("enemy#", ""))
                    ahead_pos = pos.get_position_n_steps(self._game_ai.dir, steps)
                    self._add_volatile_value(ahead_pos, "enemy")
                except:
                    assert False
                    return

        return


    def _update_tiles(self, pos_list : list[Position], observation : str, results : list[list]):
        possible_pos = []

        for pos in pos_list:
            if self._possible_observation(pos, observation):
                possible_pos.append(pos)

        if len(possible_pos) == 1:
            self._set_pos_value(possible_pos[0], True, [observation], True)
            return

        for i, pos in enumerate(pos_list):
            if pos in possible_pos:
                results[i].append(observation)
        
        return


    def _clear_volatile_memory(self):
        if len(self._volatile_memory) == 0:
            return

        action_count = self._game_ai.action_count
        memory_top = self._volatile_memory[0]

        while memory_top[0] <= action_count:
            memory_top[1].pop_volatile_memory()
            self._volatile_memory.pop(0)
            
            if len(self._volatile_memory) == 0:
                return
            
            memory_top = self._volatile_memory[0]

        return


    def _possible_observation(self, pos: Position, observation: str) -> bool:
        tile = self.get_pos_value(pos)
        
        if tile == None:
            return True

        return tile.possible_observation(observation)

    def get_volatile_memory(self):
        return self._volatile_memory
