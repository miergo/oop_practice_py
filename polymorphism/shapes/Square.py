import pygame
import random
import math

RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)


class Square:

    def __init__(self, window, max_width, max_height):
        self.window = window
        self.width_and_height = random.randrange(10, 100)
        self.color = random.choice([RED, GREEN, BLUE])
        self.x = random.randrange(1, max_width - 100)
        self.y = random.randrange(25, max_height - 100)
        self.rect = pygame.Rect(
            self.x, self.y, self.width_and_height, self.width_and_height
        )
        self.shape_type = "Square"

    def clicked_inside(self, mouse_point):
        clicked = self.rect.collidepoint(mouse_point)
        return clicked

    def get_type(self):
        return self.shape_type

    def get_area(self):
        return self.width_and_height * self.width_and_height

    def draw(self):
        pygame.draw.rect(
            self.window,
            self.color,
            (self.x, self.y, self.width_and_height, self.width_and_height),
        )
