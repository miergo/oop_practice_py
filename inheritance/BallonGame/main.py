from pygame.locals import *
import pygwidgets
import sys
import pygame
from BalloonMgr import *

# Define constants

BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
BACKGROUND_COLOR = (0, 180, 180)
WINDOW_WIDTH = 640
WINDOW_HEIGHT = 640
PANEL_HEIGHT = 60
USABLE_WINDOW_HEIGHT = WINDOW_HEIGHT - PANEL_HEIGHT
FRAMES_PER_SECOND = 30

# Initialize the world

pygame.init()
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
clock = pygame.time.Clock()

# Load assests: image(s), sounds(s), etc

oScoreDisplay = pygwidgets.DisplayText(
    window,
    (10, USABLE_WINDOW_HEIGHT + 25),
    "",
    textColor=BLACK,
    backgroundColor=None,
    width=140,
    fontSize=24,
)
oStatusDisplay = pygwidgets.DisplayText(
    window,
    (180, USABLE_WINDOW_HEIGHT + 25),
    "",
    textColor=BLACK,
    backgroundColor=None,
    width=300,
    fontSize=24,
)
oStartButton = pygwidgets.TextButton(
    window, (WINDOW_WIDTH - 110, USABLE_WINDOW_HEIGHT + 10), "Start"
)

# Initalize Variables

oBalloonMgr = BalloonMgr(window, WINDOW_WIDTH, USABLE_WINDOW_HEIGHT)
playing = False  # wait untul user clicks start

while True:
    # Check for and handle events
    n_points_earned = 0
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if playing:
            oBalloonMgr.handleEvent(event)
            the_score = oBalloonMgr.get_score()
            oScoreDisplay.setValue("Score: " + str(the_score))

        elif oStartButton.handleEvent(event):
            oBalloonMgr.start()
            oScoreDisplay.setValue("Score: 0")
            playing = True
            oStartButton.disable()

        # Do any "per frame"actions

        if playing:
            oBalloonMgr.update()
            n_popped = oBalloonMgr.get_count_popped()
            n_missed = oBalloonMgr.get_count_missed()
            oStatusDisplay.setValue(
                "Popped:  "
                + str(n_popped)
                + " Missed: "
                + str(n_missed)
                + " Out of:  "
                + str(N_BALLOONS)
            )

            if (n_popped + n_missed) == N_BALLOONS:
                playing = False
                oStartButton.enbale()

        # Clear the window
        window.fill(BACKGROUND_COLOR)

        # Draw all window elements
        if playing:
            oBalloonMgr.draw()

        pygame.draw.rect(
            window,
            GRAY,
            pygame.Rect(0, USABLE_WINDOW_HEIGHT, WINDOW_WIDTH, PANEL_HEIGHT),
        )
        oScoreDisplay.draw()
        oStatusDisplay.draw()
        oStartButton.draw()

        # update the window
        pygame.display.update()

        # slowt things down a bit
        clock.tick(FRAMES_PER_SECOND)
