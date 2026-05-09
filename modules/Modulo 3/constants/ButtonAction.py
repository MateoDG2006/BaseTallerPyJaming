class ButtonAction:
    RESUME = "resume"
    MAIN_MENU = "main_menu"
    QUIT = "quit"

    def __init__(self, action):
        self.action = action

    def __str__(self):
        return self.action

    def __repr__(self):
        return self.action

    def __eq__(self, other):
        return self.action == other.action