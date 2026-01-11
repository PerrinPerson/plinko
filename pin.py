import pygame
import misc


class Pin:
    radius: int = 2
    pos: pygame.Vector2 = pygame.Vector2(0, 0)
    color: "0x000000"

    def __init__(self, pos, radius=8, color="0x000000"):
        self.radius = radius
        self.color = color
        self.pos = pos

    def update(self, dt):
        return

    def draw(self, surface: pygame.Surface):
        pygame.draw.circle(surface, self.color, self.pos, self.radius)
