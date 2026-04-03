import unittest
from greeter import greeter

class TestGreeter(unittest.TestCase):

    def test_say_hello(self):
        g = greeter("Rishi")
        self.assertEqual(g.say_hello(), "Hello, Rishi!")

if __name__ == '__main__':
    unittest.main()
    