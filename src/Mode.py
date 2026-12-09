class Mode():
    # state machine modes:
    # treasure, powerup, attack, run
    _mode = ""

    def __init__(self, mode):
        self._mode = mode
        pass

    def set_mode(self, mode):
        self._mode = mode
        print(mode)
        return

    def get_mode(self):
        return self._mode

    def update_mode(self, enemy, energy):
        if energy <= 50:
            if enemy:
                self._mode = "run"
            else:
                self._mode = "powerup"
        else:
            if enemy:
                self._mode = "attack"
            else:
                self._mode = "treasure"
        return
