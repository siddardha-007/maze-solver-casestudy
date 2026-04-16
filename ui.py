import pygame

GREY = (200,200,200)
BLACK = (0,0,0)
WHITE = (255,255,255)
BLUE = (100,149,237)

pygame.font.init()
FONT = pygame.font.SysFont("Arial", 20)


class Button:
    def __init__(self, x, y, width, height, text):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text

    def draw(self, win):
        pygame.draw.rect(win, BLUE, self.rect)
        pygame.draw.rect(win, BLACK, self.rect, 2)

        text_surface = FONT.render(self.text, True, WHITE)
        win.blit(
            text_surface,
            (
                self.rect.x + (self.rect.width - text_surface.get_width()) // 2,
                self.rect.y + (self.rect.height - text_surface.get_height()) // 2
            )
        )

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)


def draw_ui(win, width, height, current_algo):
    pygame.draw.rect(win, GREY, (0, width, width, height))

    # Buttons
    buttons = [
        Button(20, width+20, 120, 40, "A*"),
        Button(160, width+20, 120, 40, "BFS"),
        Button(300, width+20, 120, 40, "Dijkstra"),
        Button(460, width+20, 120, 40, "Clear")
    ]

    for b in buttons:
        b.draw(win)

    # Current Algorithm Text
    text = FONT.render(f"Selected: {current_algo}", True, BLACK)
    win.blit(text, (600, width+30))

    return buttons