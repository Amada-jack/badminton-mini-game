import unittest
from game import Game, WIDTH, PADDLE_Y

class GameTests(unittest.TestCase):
    def test_left_boundary(self):
        g = Game(paddle=51)
        g.move(-1)
        self.assertEqual(g.paddle, 50)

    def test_right_boundary(self):
        g = Game(paddle=WIDTH-51)
        g.move(1)
        self.assertEqual(g.paddle, WIDTH-50)

    def test_hit(self):
        g = Game(y=PADDLE_Y-10, vx=0, vy=3)
        g.step()
        self.assertEqual(g.score, 1)
        self.assertLess(g.vy, 0)

    def test_miss(self):
        g = Game(y=460)
        g.step()
        self.assertEqual(g.lives, 2)
        self.assertEqual(g.y, 60)

    def test_game_over(self):
        g = Game(y=460, lives=1)
        g.step()
        self.assertEqual(g.lives, 0)
        y = g.y
        g.step()
        self.assertEqual(g.y, y)

    def test_wall_bounce(self):
        g = Game(x=11,vx=-3)
        g.step()
        self.assertGreater(g.vx,0)

if __name__ == '__main__':
    unittest.main()
