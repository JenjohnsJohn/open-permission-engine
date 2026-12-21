import unittest
import app


class TestCases(unittest.TestCase):
    def test_case_1(self):
        self.assertTrue(not app.permit("x",[]))

    def test_case_2(self):
        self.assertTrue(app.permit("x",[(["x"],[])]*2))

    def test_case_3(self):
        self.assertTrue(not app.permit("x",[(["x"],[]),([],["x"])]))

    def test_case_4(self):
        self.assertTrue(not app.permit("x",[("xx",[])]))
