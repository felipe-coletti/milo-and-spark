'''
The rules of the game. Nothing here knows the window, the keyboard or the
clock, so the same seed and the same steps always give the same world.
'''

import random

from settings import PLAYER_SIZE, PLAYER_SPEED, PLAYER_START, WALK_FRAMES_PER_SECOND


# The directions a character moves in, and how each changes its position.
MOVES = {'left': (-1, 0), 'right': (1, 0), 'up': (0, -1), 'down': (0, 1)}

# Frames in a walk cycle, the same in every direction.
WALK_FRAMES = 5


class Character:
    '''
    Something that walks within the world, faces where it last went and
    keeps the frame of its walk.
    '''

    def __init__(self, position, size, speed):
        self.x, self.y = position
        self.width, self.height = size
        self.speed = speed

        self.direction = 'down'
        self.frame = 0.0

    def walk(self, moves, elapsed, bounds):
        '''
        Moves elapsed seconds in each of the directions, within bounds, a
        width and a height. With more than one, it faces the last.
        '''
        reach = self.speed * elapsed
        width, height = bounds

        for direction in MOVES:
            if direction in moves:
                dx, dy = MOVES[direction]
                self.x = max(0, min(width - self.width, self.x + dx * reach))
                self.y = max(0, min(height - self.height, self.y + dy * reach))
                self.direction = direction

        self.animate(bool(moves), elapsed)

    def animate(self, moving, elapsed):
        '''
        Walks through the frames while moving; standing, it shows the first.
        '''
        if not moving:
            self.frame = 0.0
            return

        # Rounded, so that steps adding up to a whole frame reach it, instead
        # of falling short by a float's error and showing the last one again.
        self.frame = round(self.frame + WALK_FRAMES_PER_SECOND * elapsed, 9)

        if self.frame >= WALK_FRAMES:
            self.frame = 0.0


class World:
    '''
    Milo, within the screen.
    '''

    def __init__(self, width, height, seed):
        self.width = width
        self.height = height

        # Every draw of the world comes from here, never from the random
        # module itself.
        self.generator = random.Random(seed)
        self.player = Character(PLAYER_START, PLAYER_SIZE, PLAYER_SPEED)

    def update(self, elapsed, moves=()):
        '''
        Advances the world by elapsed seconds, with the player moving in
        those directions.
        '''
        self.player.walk(moves, elapsed, (self.width, self.height))
