import unittest

from settings import PLAYER_SPEED, STEP, WALK_FRAMES_PER_SECOND
from world import WALK_FRAMES, World


def walk(world, moves, steps):
    for _ in range(steps):
        world.update(STEP, moves)


class WorldTest(unittest.TestCase):
    def setUp(self):
        self.world = World(800, 600, seed=1)
        self.player = self.world.player

    def test_the_player_walks_at_its_speed(self):
        x = self.player.x
        walk(self.world, {'right'}, 60)

        self.assertAlmostEqual(self.player.x - x, PLAYER_SPEED)
        self.assertEqual(self.player.direction, 'right')

    def test_the_player_stays_on_the_screen(self):
        walk(self.world, {'left', 'up'}, 600)
        self.assertEqual((self.player.x, self.player.y), (0, 0))

        walk(self.world, {'right', 'down'}, 600)
        self.assertEqual((self.player.x, self.player.y), (800 - self.player.width, 600 - self.player.height))

    def test_with_two_directions_it_faces_the_last(self):
        walk(self.world, {'left', 'down'}, 1)
        self.assertEqual(self.player.direction, 'down')

        walk(self.world, {'right', 'up'}, 1)
        self.assertEqual(self.player.direction, 'up')

    def test_the_walk_cycles_through_its_frames(self):
        steps = round(WALK_FRAMES / WALK_FRAMES_PER_SECOND / STEP)
        frames = []

        for _ in range(steps):
            walk(self.world, {'down'}, 1)
            frames.append(int(self.player.frame))

        self.assertEqual(sorted(set(frames)), list(range(WALK_FRAMES)))
        self.assertLess(self.player.frame, 1)

    def test_standing_shows_the_first_frame(self):
        walk(self.world, {'down'}, 20)
        walk(self.world, set(), 1)

        self.assertEqual(self.player.frame, 0)
