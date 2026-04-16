import pygame
from algorithms import a_star, bfs, dijkstra
from ui import draw_ui

WIDTH = 800
ROWS = 25

WIN = pygame.display.set_mode((WIDTH, WIDTH + 100))
pygame.display.set_caption("AI Pathfinding Visualizer")

WHITE = (255,255,255)
BLACK = (0,0,0)
GREEN = (0,255,0)
RED = (255,0,0)
BLUE = (0,0,255)
YELLOW = (255,255,0)
GREY = (200,200,200)


class Node:
    def __init__(self, row, col, gap):
        self.row = row
        self.col = col
        self.x = row * gap
        self.y = col * gap
        self.color = WHITE

    def get_pos(self):
        return self.row, self.col

    def is_wall(self):
        return self.color == BLACK

    def make_start(self): self.color = GREEN
    def make_end(self): self.color = RED
    def make_wall(self): self.color = BLACK
    def make_path(self): self.color = BLUE
    def make_visited(self): self.color = YELLOW

    def reset(self): self.color = WHITE

    def draw(self, win, gap):
        pygame.draw.rect(win, self.color, (self.x, self.y, gap, gap))


def make_grid(rows, width):
    grid = []
    gap = width // rows
    for i in range(rows):
        grid.append([])
        for j in range(rows):
            grid[i].append(Node(i, j, gap))
    return grid


def draw(win, grid, rows, width, algo):
    win.fill(WHITE)
    gap = width // rows

    # draw grid nodes
    for row in grid:
        for node in row:
            node.draw(win, gap)

    # draw grid lines
    for i in range(rows):
        pygame.draw.line(win, GREY, (0, i*gap), (width, i*gap))
        pygame.draw.line(win, GREY, (i*gap, 0), (i*gap, width))

    # draw UI panel
    buttons = draw_ui(win, width, 100, algo)

    pygame.display.update()
    return buttons


def get_clicked_pos(pos, rows, width):
    gap = width // rows
    y, x = pos
    return y // gap, x // gap


def main(win, width):
    grid = make_grid(ROWS, width)

    start = None
    end = None
    algo = "A*"

    run = True
    while run:
        buttons = draw(win, grid, ROWS, width, algo)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            # LEFT CLICK
            if pygame.mouse.get_pressed()[0]:
                pos = pygame.mouse.get_pos()

                # inside grid
                if pos[1] < WIDTH:
                    row, col = get_clicked_pos(pos, ROWS, width)
                    node = grid[row][col]

                    if not start:
                        start = node
                        start.make_start()
                    elif not end:
                        end = node
                        end.make_end()
                    else:
                        node.make_wall()

                # UI buttons
                else:
                    for b in buttons:
                        if b.is_clicked(pos):
                            if b.text == "A*":
                                algo = "A*"
                            elif b.text == "BFS":
                                algo = "BFS"
                            elif b.text == "Dijkstra":
                                algo = "Dijkstra"
                            elif b.text == "Clear":
                                grid = make_grid(ROWS, width)
                                start, end = None, None

            # RIGHT CLICK → erase
            elif pygame.mouse.get_pressed()[2]:
                pos = pygame.mouse.get_pos()
                if pos[1] < WIDTH:
                    row, col = get_clicked_pos(pos, ROWS, width)
                    node = grid[row][col]
                    node.reset()
                    if node == start:
                        start = None
                    elif node == end:
                        end = None

            # KEYBOARD
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and start and end:
                    if algo == "A*":
                        a_star(lambda: draw(win, grid, ROWS, width, algo), grid, start, end)
                    elif algo == "BFS":
                        bfs(lambda: draw(win, grid, ROWS, width, algo), grid, start, end)
                    elif algo == "Dijkstra":
                        dijkstra(lambda: draw(win, grid, ROWS, width, algo), grid, start, end)

                if event.key == pygame.K_c:
                    grid = make_grid(ROWS, width)
                    start, end = None, None

    pygame.quit()


main(WIN, WIDTH)