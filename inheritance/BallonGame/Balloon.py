import pygame
import random
from pygame.locals import *
import pygwidgets
from BalloonConstants import *
from abc import ABC, abstractmethod


class Balloon(ABC):

    pop_sound_loaded = False
    pop_sound = None  # load when first balloon is created

    @abstractmethod
    def __init__(
        self, window, max_width, max_height, ID, oImage, size, npoints, speed_y
    ):
        self.window = window
        self.ID = ID
        self.balloonImage = oImage
        self.size = size
        self.npoints = npoints
        self.speed_y = speed_y

        if not Balloon.pop_sound_loaded:  # Load first time only
            Balloon.pop_sound_loaded = True
            Balloon.pop_sound = pygame.mixer.Sound("sounds/balloonPop.wav")
        balloon_rect = self.balloonImage.getRect()
        self.width = balloon_rect.width
        self.height = balloon_rect.height
        # Position so ballon is within the width of the window,
        # but below the bottom
        self.x = random.randrange(max_width - self.width)
        self.y = max_height + random.randrange(75)
        self.balloonImage.setLoc((self.x, self.y))

    def clicked_inside(self, mouse_point):
        myRect = pygame.Rect(self.x, self.y, self.width, self.height)
        if myRect.collidepoint(mouse_point):
            Balloon.pop_sound.play()
            return True, self.npoints  # Means it was hit
        else:
            return False, 0  # Means it was not hit, no points

    def update(self):
        self.y = self.y - self.speed_y  # Update y position by speed
        self.balloonImage.setLoc((self.x, self.y))
        if self.y < -self.height:  # off the top of the window
            return BALLOON_MISSED
        else:
            return BALLOON_MOVING

    def draw(self):
        self.balloonImage.draw()

    def __del__(self):
        return (self.size, "Balloon", self.ID, " is going away")


class BalloonSmall(Balloon):
    balloonImage = pygame.image.load("images/redBalloonSmall.png")

    def __init__(self, window, max_width, max_height, ID):
        oImage = pygwidgets.Image(window, (0, 0), BalloonSmall.balloonImage)
        super().__init__(window, max_width, max_height, ID, oImage, "Small", 30, 3.1)


class BalloonMedium(Balloon):
    balloonImage = pygame.image.load("images/redBalloonMedium.png")

    def __init__(self, window, max_width, max_height, ID):
        oImage = pygwidgets.Image(window, (0, 0), BalloonMedium.balloonImage)
        super().__init__(window, max_width, max_height, ID, oImage, "Medium", 20, 2.2)


class BalloonLarge(Balloon):
    balloonImage = pygame.image.load("images/redBalloonLarge.png")

    def __init__(self, window, max_width, max_height, ID):
        oImage = pygwidgets.Image(window, (0, 0), BalloonLarge.balloonImage)
        super().__init__(window, max_width, max_height, ID, oImage, "Large", 10, 1.5)
