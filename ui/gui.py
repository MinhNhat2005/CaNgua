import pygame
from ui.components.board_view import BoardView
from ui.components.piece_view import PieceView
from ui.components.menu_view import MenuView
from ui.components.mode_selection_view import ModeSelectionView
from ui.components.dice_view import DiceView
from ui.components.status_bar import StatusBar
from core.game_manager import GameManager
from players.human_player import HumanPlayer
from AI.random_bot import RandomBot
from ui.components.setting_view import SettingView
from ui.components.guide_view import GuideView


class GUI:
    def __init__(self, game_manager):
        pygame.init()
        self.screen_width = 900
        self.screen_height = 700
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("Game Cờ Cá Ngựa")

        self.game_manager = game_manager

        # --- UI Components ---
        self.board_view = BoardView(self.screen, self.game_manager)
        self.menu_view = MenuView(self.screen)
        self.mode_selection_view = ModeSelectionView(self.screen)
        self.dice_view = DiceView(self.screen, self.board_view)
        self.piece_view = PieceView(self.screen, self.board_view)
        self.status_bar = StatusBar(self.screen)
        self.setting_view = SettingView(self.screen)
        self.guide_view = GuideView(self.screen)

        # Vẽ ban đầu
        self.state = "menu"  # menu, mode_selection, game

    # ==========================================================
    # VÒNG LẶP CHÍNH
    # ==========================================================
    def run(self):
        running = True
        clock = pygame.time.Clock()

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    self.handle_click(event.pos)

            self.draw()
            pygame.display.flip()
            clock.tick(60)

        pygame.quit()

    # ==========================================================
    # XỬ LÝ CLICK
    # ==========================================================
    def handle_click(self, pos):
        if self.state == "menu":
            action = self.menu_view.handle_click(pos)
            if action == "play":
                self.state = "mode_selection"
            elif action == "setting":
                self.state = "setting"
            elif action == "guide":
                self.state = "guide"
            elif action == "back":
                pygame.event.post(pygame.event.Event(pygame.QUIT))

        elif self.state == "setting":
            if self.setting_view.handle_click(pos) == "back":
                self.state = "menu"

        elif self.state == "guide":
            if self.guide_view.handle_click(pos) == "back":
                self.state = "menu"

        elif self.state == "mode_selection":
            action = self.mode_selection_view.handle_click(pos)
            if action in ["players_offline", "player_vs_bot"]:
                self.game_manager.setup_game([
                    {"type":"human","name":"Player1"},
                    {"type":"bot","name":"Bot"}
                ])
                self.state = "game"
            elif action == "2_players_online":
                print("Chế độ 2 người chơi online (chưa triển khai)")
            elif action == "back":
                self.state = "menu"

        elif self.state == "game":
            # Click vào nút Back
            if self.status_bar.is_back_clicked(pos):
                self.state = "mode_selection"
                return

            # Click vào xúc xắc
            dice_color = self.dice_view.check_click(pos)
            if dice_color:
                dice_value = self.game_manager.roll_dice(dice_color)
                self.status_bar.set_message(f"{dice_color.upper()} rolled {dice_value}!")
                return

            # Click chọn quân cờ để di chuyển
            current_player = self.game_manager.get_current_player()
            dice_value = self.game_manager.last_dice_value

            if dice_value:
                for piece in current_player.pieces:
                    if piece.is_in_stable():
                        x, y = self.piece_view.get_stable_pos(piece.color, piece.id)
                    else:
                        gx, gy = self.game_manager.path_to_grid(piece.position)
                        x, y = self.board_view.get_cell_pos(gx, gy)

                    rect = pygame.Rect(x, y, 30, 30)
                    if rect.collidepoint(pos):
                        if piece.can_move(dice_value, self.game_manager.board):
                            moved = current_player.move_piece(piece, dice_value, self.game_manager.board)
                            if moved:
                                self.status_bar.set_message(f"{current_player.color.upper()} moved a piece!")
                                self.game_manager.next_turn()
                        else:
                            self.status_bar.set_message("Không đi được quân này!")
                        break

    # ==========================================================
    # VẼ GIAO DIỆN
    # ==========================================================
    def draw(self):
        self.screen.fill((50, 50, 50))

        if self.state == "menu":
            self.menu_view.draw()
        elif self.state == "setting":
            self.setting_view.draw()
        elif self.state == "guide":
            self.guide_view.draw()
        elif self.state == "mode_selection":
            self.mode_selection_view.draw()
        elif self.state == "game":
            # Vẽ bàn cờ
            self.board_view.draw()
            # Vẽ quân trong chuồng
            self.piece_view.draw_stables(self.game_manager.players)
            # Vẽ quân trên bàn
            for player in self.game_manager.players:
                for piece in player.pieces:
                    if not piece.is_in_stable() and not piece.finished:
                        gx, gy = self.game_manager.path_to_grid(piece.position)
                        x, y = self.board_view.get_cell_pos(gx, gy)
                        self.piece_view.draw_piece(x, y, piece.color)
            # Vẽ xúc xắc
            self.dice_view.draw()
            # Vẽ thanh trạng thái
            self.status_bar.draw(self.game_manager)

   