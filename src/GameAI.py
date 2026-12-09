#!/usr/bin/env python

"""GameAI.py: INF1771 GameAI File - Where Decisions are made."""
#############################################################
#Copyright 2020 Augusto Baffa
#
#Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:
#
#The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.
#
#THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
#
#############################################################
__author__      = "Augusto Baffa"
__copyright__   = "Copyright 2020, Rio de janeiro, Brazil"
__license__ = "GPL"
__version__ = "1.0.0"
__email__ = "abaffa@inf.puc-rio.br"
#############################################################

import random
from Map.Position import Position
from enum import Enum
from typing import List, Dict

from astar import bfs, astar, manhattan_distance
from Memory import Memory
from Mode import Mode
from map import Position as Pos

# <summary>
# Game AI Example
# </summary>
class GameAI():

    player = Position()
    state = "ready"
    dir = "north"
    score = 0
    energy = 0
    initial_mode = "treasure"
    last_action = ""
    action_count = 0
    path = []


    def __init__(self):
        self.memory = Memory(self)
        self.mode = Mode(self.initial_mode)
        self.path = []
        pass


    # <summary>
    # Refresh player status
    # </summary>
    # <param name="x">player position x</param>
    # <param name="y">player position y</param>
    # <param name="dir">player direction</param>
    # <param name="state">player state</param>
    # <param name="score">player score</param>
    # <param name="energy">player energy</param>
    def SetStatus(self, x: int, y: int, dir: str, state: str, score: int, energy: int):
        self.SetPlayerPosition(x, y)
        self.dir = dir.lower()

        self.state = state
        self.score = score
        self.energy = energy

        if state == "ready":
            self.mode.set_mode(self.initial_mode)
            self.memory.initialize_map_grid()
            self.memory.set_player_pos(x, y)
            self.action_count = 0
            self.path = []


    # <summary>
    # Get list of observable adjacent positions
    # </summary>
    # <returns>List of observable adjacent positions</returns>
    def GetCurrentObservableAdjacentPositions(self) -> List[Position]:
        return self.GetObservableAdjacentPositions(self.player)
        
    def GetObservableAdjacentPositions(self, pos):
        ret = []

        ret.append(Position(pos.x - 1, pos.y))
        ret.append(Position(pos.x + 1, pos.y))
        ret.append(Position(pos.x, pos.y - 1))
        ret.append(Position(pos.x, pos.y + 1))

        return ret


    # <summary>
    # Get list of all adjacent positions (including diagonal)
    # </summary>
    # <returns>List of all adjacent positions (including diagonal)</returns>
    def GetAllAdjacentPositions(self):
    
        ret = []

        ret.append(Position(self.player.x - 1, self.player.y - 1))
        ret.append(Position(self.player.x, self.player.y - 1))
        ret.append(Position(self.player.x + 1, self.player.y - 1))

        ret.append(Position(self.player.x - 1, self.player.y))
        ret.append(Position(self.player.x + 1, self.player.y))

        ret.append(Position(self.player.x - 1, self.player.y + 1))
        ret.append(Position(self.player.x, self.player.y + 1))
        ret.append(Position(self.player.x + 1, self.player.y + 1))

        return ret

    def NextPositionAhead(self, steps):
        ret = None
        if self.dir == "north":
            ret = Position(self.player.x, self.player.y - steps)
        elif self.dir == "east":
            ret = Position(self.player.x + steps, self.player.y)
        elif self.dir == "south":
            ret = Position(self.player.x, self.player.y + steps)
        elif self.dir == "west":
            ret = Position(self.player.x - steps, self.player.y)
        return ret

    # <summary>
    # Get next forward position
    # </summary>
    # <returns>next forward position</returns>
    def NextPosition(self) -> Position:
        return self.NextPositionAhead(1)
        
    def NextPosition(self):
    
        ret = None
        
        if self.dir == "north":
            ret = Position(self.player.x, self.player.y - 1)
                
        elif self.dir == "east":
                ret = Position(self.player.x + 1, self.player.y)
                
        elif self.dir == "south":
                ret = Position(self.player.x, self.player.y + 1)
                
        elif self.dir == "west":
                ret = Position(self.player.x - 1, self.player.y)

        return ret
    

    # <summary>
    # Player position
    # </summary>
    # <returns>player position</returns>
    def GetPlayerPosition(self):
        return Position(self.player.x, self.player.y)


    def oposite_dir(self) -> str:
        if self.dir == "north":
            return "south"
        elif self.dir == "south":
            return "north"
        elif self.dir == "east":
            return "west"
        elif self.dir == "west":
            return "east"
        return ""


    # <summary>
    # Set player position
    # </summary>
    # <param name="x">x position</param>
    # <param name="y">y position</param>
    def SetPlayerPosition(self, x: int, y: int):
        self.player.x = x
        self.player.y = y
    

    # <summary>
    # Observations received
    # </summary>
    # <param name="o">list of observations</param>
    def GetObservations(self, o):
        enemy_near = False
        damaged = False

        self.memory.save_observations(self.player, o)
        # self.memory.print_memory()
        # IMPLEMENTAR
        # como sua solucao vai tratar as observacoes?
        # como seu bot vai memorizar os lugares por onde passou?
        # aqui, recebe-se as observacoes dos sensores para as
        # coordenadas atuais do player
        for s in o:
        
            if s == "blocked":
                pass
            
            elif s == "steps":
                pass
            
            elif s == "breeze":
                pass

            elif s == "flash":
                pass

            elif s == "blueLight":
                pass

            elif s == "redLight":
                pass

            elif s == "greenLight":
                pass

            elif s == "weakLight":
                pass

            elif s == "damage":
                damaged = True
                pass

            elif s == "hit":
                pass
            
            elif s.startswith("enemy#"):
                try:
                    steps = int(s.replace("enemy#", ""))
                    if steps <= 8:
                        enemy_near = True
                except:
                    pass

        self.mode.update_mode(enemy_near, self.energy - (10 * damaged))


    # <summary>
    # No observations received
    # </summary>
    def GetObservationsClean(self):
        self.memory.save_observations(self.player, [])
        # self.memory.print_memory()
        # IMPLEMENTAR
        # como "apagar/esquecer" as observacoes?
        # devemos apagar as atuais para poder receber novas
        # se nao apagarmos, as novas se misturam com as anteriores
        pass
    

    # <summary>
    # Get Decision
    # </summary>
    # <returns>command string to new decision</returns>
    def GetDecision(self) -> str:

        # IMPLEMENTAR
        # Qual a decisão do seu bot?

        # A cada ciclo, o bot segue os passos:
        # 1- Solicita observações
        # 2- Ao receber observações:
        # 2.1 - chama "GetObservationsClean()" para apagar as anteriores
        # 2.2 - chama "GetObservations(_)" passando as novas observacoes
        # 3- chama "GetDecision()" para perguntar o que deve fazer agora
        # 4- envia decisão ao servidor
        # 5- após ação enviada, reinicia voltando ao passo 1

        current_tile = self.memory.get_pos_value(self.player)
        if current_tile != None:
            tile_obs = current_tile.get_value()
        current_mode = self.mode.get_mode()

        action = ""

        if current_tile != None:
            if "blueLight" in tile_obs:
                action = "pegar_ouro"
            elif self.energy <= 50 and "redLight" in tile_obs:
                action = "pegar_powerup"
            elif current_mode == "treasure":
                if self.path != []:
                    if self.path[0] == (self.player.x, self.player.y):
                        self.path.pop(0)
                        self.last_action = action
                        self.action_count += 1
                        return action
                    action = self.go_to(self.path[0])
                    if action == "":
                        self.path = []
                    if action == "andar" or action == "andar_re":
                        self.path.pop(0)
                else:
                    self.find_safe()
            elif current_mode == "powerup":
                if self.path != []:
                    if self.path[0] == (self.player.x, self.player.y):
                        self.path.pop(0)
                        self.last_action = action
                        self.action_count += 1
                        return action
                    action = self.go_to(self.path[0])
                    if action == "":
                        self.path = []
                    if action == "andar" or action == "andar_re":
                        self.path.pop(0)
                else:
                    self.find_safe()
            elif current_mode == "attack":
                action = self.hunt_enemy()
                if action == "":
                    self.mode.set_mode("treasure")
            elif current_mode == "run":
                action = self.get_escape_route()
                if action == "":
                    self.mode.set_mode("treasure")

        # Exemplo de decisão aleatória:
        # n = random.randint(0,7)

        # if n == 0:
        #     action = "virar_direita"
        # elif n == 1:
        #     action = "virar_esquerda"
        # elif n == 2:
        #     action = "andar"
        # elif n == 3:
        #     self.memory.print_memory()
        #     action = "atacar"
        # elif n == 4:
        #     action = "pegar_ouro"
        # elif n == 5:
        #     action = "pegar_anel"
        # elif n == 6:
        #     action = "pegar_powerup"
        # elif n == 7:
        #     action = "andar_re"

        self.last_action = action
        self.action_count += 1

        return action

    def get_closest_enemy(self):
        min_dist = -1
        position = None
        player_pos = (self.player.x, self.player.y)

        for _, tile in self.memory.get_volatile_memory():
            if tile == None:
                continue
            if "enemy" in tile.volatile:
                tile_pos = (tile.pos.x, tile.pos.y)
                dist = manhattan_distance(player_pos, tile_pos)
                if dist < min_dist or position == None:
                    min_dist = dist
                    position = tile.pos

        return position

    def get_escape_route(self) -> str:
        enemy_pos = self.get_closest_enemy()
        if enemy_pos == None:
            return ""

        player_pos = (self.player.x, self.player.y)

        dx = enemy_pos[0] - player_pos[0]
        dy = enemy_pos[1] - player_pos[1]

        if dx == 0 and dy == 0:
            return ""

        if abs(dx) >= abs(dy):
            if dx > 0:
                target = (player_pos[0] - 1, player_pos[1])
            else:
                target = (player_pos[0] + 1, player_pos[1])
        elif dy != 0:
            if dy > 0:
                target = (player_pos[0], player_pos[1] - 1)
            else:
                target = (player_pos[0], player_pos[1] + 1)
        else:
            return ""

        if not self.is_safe(target):
            return ""

        pos_x, pos_y = target
        target_tile = self.memory.get_pos_value(Pos(pos_x, pos_y))
        if target_tile == None:
            return ""

        return self.go_to(target)

    def hunt_enemy(self) -> str:
        enemy_pos = self.get_closest_enemy()
        if enemy_pos == None:
            return ""

        player_pos = (self.player.x, self.player.y)
        dx = enemy_pos[0] - player_pos[0]
        dy = enemy_pos[1] - player_pos[1]

        if dx == 0 and dy == 0:
            return ""

        if dx == 0 or dy == 0:
            if dx > 0:
                enemy_dir = "east"
            elif dx < 0:
                enemy_dir = "west"
            elif dy > 0:
                enemy_dir = "south"
            else:
                enemy_dir = "north"

            if self.dir != enemy_dir:
                directions = ["north", "east", "south", "west"]
                turns = (directions.index(enemy_dir) - directions.index(self.dir)) % 4
                if turns == 1:
                    return "virar_direita"
                elif turns == 3:
                    return "virar_esquerda"

            if abs(dx) + abs(dy) <= 6:
                return "atacar"

            return "andar"

        if abs(dx) <= abs(dy):
            if dx > 0:
                target = (player_pos[0] + 1, player_pos[1])
            else:
                target = (player_pos[0] - 1, player_pos[1])
        elif dy != 0:
            if dy > 0:
                target = (player_pos[0], player_pos[1] + 1)
            else:
                target = (player_pos[0], player_pos[1] - 1)
        else:
            return ""

        if not self.is_safe(target):
            return ""

        pos_x, pos_y = target
        target_tile = self.memory.get_pos_value(Pos(pos_x, pos_y))
        if target_tile == None:
            return ""

        return self.go_to(target)

    def find_safe(self):
        posicoes = bfs(self.is_safe, (self.player.x, self.player.y), self.is_dst)
        if posicoes == None:
            return
        self.path = posicoes[1:]

    def is_safe(self, pos) -> bool:
        x, y = pos
        position = Pos(x, y)
        tile = self.memory.get_pos_value(position)
        if tile == None:
            return False
        tile_obs = tile.get_value()

        return not ("blocked" in tile_obs or "breeze" in tile_obs or "flash" in tile_obs or "steps" in tile_obs)

    def is_dst(self, pos) -> bool:
        x, y = pos
        position = Pos(x, y)
        tile = self.memory.get_pos_value(position)
        if tile == None or tile.is_certain():
            return False
        tile_obs = tile.get_value()

        return not ("blocked" in tile_obs or "breeze" in tile_obs or "flash" in tile_obs or "steps" in tile_obs)

    def go_to(self, target: tuple[int, int]) -> str:
        target_x, target_y = target
        dx = target_x - self.player.x
        dy = target_y - self.player.y

        direction = ""

        if dx == 0:
            if dy == -1:
                direction = "north"
            elif dy == 1:
                direction = "south"
        elif dx == -1:
            direction = "west"
        elif dx == 1:
            direction = "east"

        if direction == "":
            return ""

        directions = ["north", "east", "south", "west"]
        actions = ["andar", "virar_direita", "andar_re", "virar_esquerda"]
        turns = (directions.index(direction) - directions.index(self.dir)) % 4

        return actions[turns]
