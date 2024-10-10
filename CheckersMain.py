from tabnanny import check

import pygame
from pygame import gfxdraw


pygame.init()

icon = pygame.image.load("Images/Checkerboard.jpg")

WINDOW_WIDTH = 600
WINDOW_HEIGHT = 600

screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Checkers")
pygame.display.set_icon(icon)

board_surface = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
checker_surface = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
highlight_surface = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)

running = True


BOARD_SIZE = 8
if BOARD_SIZE % 2 != 0:
    BOARD_SIZE += 1
HALF_SIZE = BOARD_SIZE // 2
SQUARE_SIZE = WINDOW_WIDTH // BOARD_SIZE
CHECKERS_PER_TEAM = (HALF_SIZE - 1) * (HALF_SIZE)

team0_checkers = [None for _ in range(CHECKERS_PER_TEAM)]
team1_checkers = [None for _ in range(CHECKERS_PER_TEAM)]
all_checkers = [None for _ in range(CHECKERS_PER_TEAM * 2)]

turn = 0
jump_possible = False
moves_highlighted = None


highlight = [None for _ in range(4)]
checker_clicked = None



class Board:
    def __init__(self, color1, color2):
        self.board = [[None for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]
        for i in range(BOARD_SIZE):
            for j in range(BOARD_SIZE):
                if (j + i) % 2 == 0:
                    square_color = color2
                else:
                    square_color = color1
                self.square = Square((j * (WINDOW_WIDTH // BOARD_SIZE)), (i * (WINDOW_HEIGHT // BOARD_SIZE)), SQUARE_SIZE, SQUARE_SIZE, square_color)
                self.board[j][i] = self.square

    def get_square(self, x, y):
        return self.board[x][y]


class Square:
    def __init__(self, x, y, width, height, color):
        self.square = pygame.draw.rect(board_surface, color, (x, y, width, height))
        self.x = x
        self.y = y
        self.size = width
        self.coordinates = [(self.x // (WINDOW_WIDTH // BOARD_SIZE)), (self.y // (WINDOW_HEIGHT // BOARD_SIZE))]

class Highlight:
    def __init__(self, x, y, id):
        self.rect = pygame.draw.rect(highlight_surface, (255, 255, 0, 75), (x * SQUARE_SIZE, y * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))
        self.id = id
        self.coordinates = [x, y]
        global moves_highlighted
        moves_highlighted = True

def remove_highlights():
    global highlight
    for highlight in highlight:
        if highlight != None:
            highlight.coordinates = [-1,-1]
    highlight = [None for _ in range(4)]


def change_turn():
    global turn, jump_possible
    jump_possible = False
    turn = 1 - turn
    team_checkers = team0_checkers if turn == 0 else team1_checkers
    print(turn)
    jump_possible = False
    for jump_checker in team_checkers:
        if jump_checker.check_move(jump_checker.coordinates[0] + 1, jump_checker.coordinates[1] + 1 * jump_checker.y_mod) == False and jump_checker.check_jump(jump_checker.coordinates[0] + 2, jump_checker.coordinates[1] + 2 * jump_checker.y_mod):
            jump_possible = True
            #print(jump_checker.id)
        if jump_checker.check_move(jump_checker.coordinates[0] - 1, jump_checker.coordinates[1] + 1 * jump_checker.y_mod) == False and jump_checker.check_jump(jump_checker.coordinates[0] - 2, jump_checker.coordinates[1] + 2 * jump_checker.y_mod):
            jump_possible = True
            #print(jump_checker.id)

class Checker():
    def __init__(self, x, y, team, color, radius, board, id):
        self.abs_coords = [(x * SQUARE_SIZE + SQUARE_SIZE // 2), (y * SQUARE_SIZE + SQUARE_SIZE // 2)]
        self.coordinates = [x, y]
        self.radius = radius
        self.can_jump = False
        self.checker_to_jump = []
        self.team = team
        self.y_mod = -1 if self.team == 1 else 1
        self.color = color
        self.previous_abs_coords = [-SQUARE_SIZE, -SQUARE_SIZE]
        self.id = id
        self.draw_checker()


    def draw_checker(self):
        checker_surface.fill((0,0,0,0), (self.previous_abs_coords[0], self.previous_abs_coords[1], SQUARE_SIZE, SQUARE_SIZE))
        highlight_surface.fill((0,0,0,0))
        gfxdraw.aacircle(checker_surface, self.abs_coords[0], self.abs_coords[1], self.radius, self.color)
        gfxdraw.filled_circle(checker_surface, self.abs_coords[0], self.abs_coords[1], self.radius, self.color)

    def move(self, dx, dy):
        self.previous_abs_coords = [i - SQUARE_SIZE // 2 for i in self.abs_coords]
        self.coordinates[0] = dx
        self.coordinates[1] = dy
        dx *= SQUARE_SIZE
        dy *= SQUARE_SIZE
        self.abs_coords[0] = dx + SQUARE_SIZE // 2
        self.abs_coords[1] = dy + SQUARE_SIZE // 2
        self.draw_checker()
        global moves_highlighted
        moves_highlighted = False
        #remove_highlights()
        change_turn()

    def is_clicked(self, mouse_pos):
        distance = ((mouse_pos[0] - self.abs_coords[0]) ** 2 + (mouse_pos[1] - self.abs_coords[1]) ** 2) ** 0.5
        if distance <= self.radius:
            self.show_moves()
            #print("clicked:", self.id)
            return True
        global checker_clicked
        return checker_clicked

    def show_moves(self):
        highlight_surface.fill((255,255,255,0))
        self.checker_to_jump = []
        self.can_jump = 0
        if self.check_move(self.coordinates[0] - 1, self.coordinates[1] + 1 * self.y_mod) and jump_possible == False:
            highlight[0] = Highlight(self.coordinates[0] - 1, self.coordinates[1] + 1 * self.y_mod, self.id)
        elif self.check_jump(self.coordinates[0] - 2, self.coordinates[1] + 2 * self.y_mod):
            highlight[0] = Highlight(self.coordinates[0] - 2, self.coordinates[1] + 2 * self.y_mod, self.id)
            print(self.id)
        if self.check_move(self.coordinates[0] + 1, self.coordinates[1] + 1 * self.y_mod) and jump_possible == False:
            highlight[1] = Highlight(self.coordinates[0] + 1, self.coordinates[1] + 1 * self.y_mod, self.id)
        elif self.check_jump(self.coordinates[0] + 2, self.coordinates[1] + 2 * self.y_mod):
            highlight[1] = Highlight(self.coordinates[0] + 2, self.coordinates[1] + 2 * self.y_mod, self.id)
            print(self.id)

    def check_coords(self):
        return self.coordinates

    def check_move(self, x, y):
        for checker in all_checkers:
            if checker.coordinates[0] == x and checker.coordinates[1] == y:
                return False
        return True

    def check_jump(self, x, y):
        for checker in all_checkers:
            if checker.coordinates[0] == x and checker.coordinates[1] == y:
                return False
            if checker.coordinates[0] == self.coordinates[0] + (x - self.coordinates[0]) * .5 and checker.coordinates[1] == self.coordinates[1] + (y - self.coordinates[1]) * .5:
                if checker.team == self.team:
                    return False
                else:
                    self.checker_to_jump.append(checker)
            if x < 0 or x > 8 or y < 0 or y > 8:
                return False
        print(checker.coordinates[0] == self.coordinates[0] + (x - self.coordinates[0]) * .5 and checker.coordinates[1] == self.coordinates[1] + (y - self.coordinates[1]) * .5)
        if self.checker_to_jump != False:
            self.can_jump += 1
            return True



def draw_checkers(teams, rows_per_team, checkers_per_row, board, color1, color2):
    checker_surface.fill((255,255,255,0))
    for i in range(teams):
        for j in range(rows_per_team):
            if i == 0:
                color = color2
                y = j
            elif i == 1:
                color = color1
                y = j + HALF_SIZE + 1
            for k in range(checkers_per_row):
                if y % 2 == 0:
                    x = k * 2 + 1
                elif y % 2 != 0:
                    x = k * 2
                checker = Checker(x, y, i, color, SQUARE_SIZE // 3, board, ((k + j * HALF_SIZE) + (i * CHECKERS_PER_TEAM)))
                if i == 0:
                    team0_checkers[k + j * HALF_SIZE] = checker
                if i == 1:
                    team1_checkers[k + j * HALF_SIZE] = checker
                all_checkers[k + j * HALF_SIZE + i * CHECKERS_PER_TEAM] = checker

                


def init_game():
    board = Board((100, 100, 100), (50, 50, 50))
    draw_checkers(2, (HALF_SIZE - 1), HALF_SIZE, board, (200, 50, 50), (0, 0, 0))


def find_checker(circle_center, radius, mouse_pos):
    distance = ((mouse_pos[0] - circle_center[0]) ** 2 + (mouse_pos[1] - circle_center[1]) ** 2) ** 0.5
    return distance <= radius

while running:
    for event in pygame.event.get():

        if event.type == pygame.WINDOWEXPOSED:
            init_game()
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = event.pos
            if turn == 0:
                for checker in team0_checkers:
                    checker_clicked = checker.is_clicked(mouse_pos)
            elif turn == 1:
                for checker in team1_checkers:
                    checker_clicked = checker.is_clicked(mouse_pos)
            if moves_highlighted == True and checker_clicked != True:
                if highlight[0].rect.collidepoint(mouse_pos):
                    checker_to_move = all_checkers[highlight[0].id]
                    checker_to_move.move(highlight[0].coordinates[0], highlight[0].coordinates[1])
                elif highlight[1].rect.collidepoint(mouse_pos):
                    checker_to_move = all_checkers[highlight[1].id]
                    checker_to_move.move(highlight[1].coordinates[0], highlight[1].coordinates[1])
                else:
                    highlight_surface.fill((0,0,0,0))
            checker_clicked = None


        screen.blit(board_surface, (0,0))
        screen.blit(checker_surface, (0, 0))
        screen.blit(highlight_surface, (0,0))

        pygame.display.flip()
        if event.type == pygame.QUIT:
            pygame.quit()
            running = False