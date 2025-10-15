import pygame
import random
from pygame.locals import *
import pygwidgets
from BalloonConstants import *
from Balloon import *


class BalloonMgr:
    def __init__(self, window, max_width, max_height):
        self.window = window
        self.max_width = max_width
        self.max_height = max_height

    def start(self):
        self.balloon_list = []
        self.n_popped = 0
        self.n_missed = 0
        self.score = 0

        for balloon_num in range(0, N_BALLOONS):
            random_balloon_class = random.choice(
                [BalloonSmall, BalloonMedium, BalloonLarge]
            )
            oBalloon = random_balloon_class(
                self.window, self.max_width, self.max_height, balloon_num
            )
            self.balloon_list.append(oBalloon)

    def handleEvent(self, event):
        if event.type == MOUSEBUTTONDOWN:
            # Go 'reversed' so top most balloon gets popped
            for oBalloon in reversed(self.balloon_list):
                was_hit, npoints = oBalloon.clicked_inside(event.pos)
                if was_hit:
                    if npoints > 0:
                        self.balloon_list.remove(oBalloon)
                        self.n_popped = self.n_popped + 1
                        self.score = self.score + npoints

    def update(self):
        for oBalloon in self.balloon_list:
            status = oBalloon.update()
            if status == BALLOON_MISSED:
                self.balloon_list.remove(oBalloon)
                self.n_missed += 1

    def get_score(self):
        return self.get_score

    def get_count_popped(self):
        return self.n_popped

    def get_count_missed(self):
        return self.n_missed

    def draw(self):
        for oBalloon in self.balloon_list:
            oBalloon.draw()
