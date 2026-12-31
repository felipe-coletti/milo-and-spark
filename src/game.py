import random

import pygame

from graphics.character_skin import CharacterSkin
from resources import ASSETS
from settings import FPS, MAX_FRAME, SKY_COLOR, STEP, TITLE, WINDOW_SIZE
from world import World


# The keys that move the player, by direction.
KEYS = {
    'left': (pygame.K_LEFT, pygame.K_a),
    'right': (pygame.K_RIGHT, pygame.K_d),
    'up': (pygame.K_UP, pygame.K_w),
    'down': (pygame.K_DOWN, pygame.K_s),
}


class Game:
    '''
    The window and the loop around a world. Without a seed, one is drawn;
    the window's title shows it, so the game can be played again.
    '''

    def __init__(self, seed=None):
        self.seed = random.randrange(2**32) if seed is None else seed
        self.world = World(*WINDOW_SIZE, self.seed)

        self.screen = pygame.display.set_mode(WINDOW_SIZE)
        pygame.display.set_caption(f'{TITLE} - Seed {self.seed}')

        self.skin = CharacterSkin(ASSETS / 'images' / 'characters' / 'milo' / 'milo.png')

        self.clock = pygame.time.Clock()
        self.running = True

        # Seconds that passed and the world has not advanced yet.
        self.pending = 0.0

    def run(self):
        '''
        Plays until the player quits.
        '''
        while self.running:
            elapsed = self.clock.tick(FPS) / 1000

            self.handle_events()
            self.advance(elapsed, self.moves())
            self.draw()

    def handle_events(self):
        '''
        Takes what the player and the system did since the last frame.
        '''
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def moves(self):
        '''
        The directions whose keys are held.
        '''
        keys = pygame.key.get_pressed()

        return {direction for direction, codes in KEYS.items() if any(keys[code] for code in codes)}

    def advance(self, elapsed, moves=()):
        '''
        Advances the world by the time that passed, in whole steps; what
        is left of a step waits for the next frame.
        '''
        self.pending += min(elapsed, MAX_FRAME)

        while self.pending >= STEP:
            self.world.update(STEP, moves)
            self.pending -= STEP

    def draw(self):
        '''
        Draws the world on the window.
        '''
        self.screen.fill(SKY_COLOR)

        player = self.world.player
        frame = self.skin.frames[player.direction][int(player.frame)]
        self.screen.blit(frame, (round(player.x), round(player.y)))

        pygame.display.flip()
