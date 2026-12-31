import unittest

import pygame

from game import Game
from settings import MAX_FRAME, STEP


class CountedWorld:
    '''
    Stands in for the world and keeps the steps it was given.
    '''

    def __init__(self):
        self.steps = []

    def update(self, elapsed, moves=()):
        self.steps.append(elapsed)


class GameTest(unittest.TestCase):
    def setUp(self):
        pygame.init()
        self.addCleanup(pygame.quit)
        self.game = Game(seed=1)

    def test_the_world_advances_in_whole_steps(self):
        self.game.world = world = CountedWorld()

        self.game.advance(STEP * 2.5)
        self.assertEqual(world.steps, [STEP] * 2)

        # The half step left over counts toward the next frame.
        self.game.advance(STEP * 0.6)
        self.assertEqual(world.steps, [STEP] * 3)

    def test_a_stall_is_not_caught_up_with_whole(self):
        self.game.world = world = CountedWorld()
        self.game.advance(60)

        self.assertLessEqual(len(world.steps), MAX_FRAME / STEP + 1)

    def test_closing_the_window_ends_the_game(self):
        pygame.event.post(pygame.event.Event(pygame.QUIT))
        self.game.run()

        self.assertFalse(self.game.running)
