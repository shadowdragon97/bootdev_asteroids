import pygame
import unittest
from circleshape import CircleShape

class TestCollision(unittest.TestCase):
    def test_collision(self):
        # Create two CircleShape objects that are overlapping
        shape1 = CircleShape(100, 100, 20)
        shape2 = CircleShape(110, 110, 20)
        self.assertTrue(shape1.collides_with(shape2), "Collision not detected when shapes overlap")

    def test_no_collision(self):
        # Create two CircleShape objects that are not overlapping
        shape1 = CircleShape(100, 100, 20)
        shape2 = CircleShape(150, 150, 20)
        self.assertFalse(shape1.collides_with(shape2), "Collision detected when shapes do not overlap")

if __name__ == '__main__':
    unittest.main()
