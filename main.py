from core.game_manager import GameManager
from ui.gui import GUI

def main():
    game = GameManager()
    game.setup_game()

    gui = GUI(game)
    gui.run()

if __name__ == "__main__":
    main()
