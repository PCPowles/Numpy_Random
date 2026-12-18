# test2.py -->> diviz_by
import unittest
from test1 import diviz_by

class TestRunClass(unittest.TestCase):
    def test_runner(self):
        self.assertTrue(diviz_by(10, 2))
        self.assertFalse(diviz_by(10, 3))
        
if __name__=="__main__":
    unittest.main()













































'''
import unittest
from test1 import divis_by

class TestClass(unittest.TestCase):
    def testRunner(self):
        self.assertTrue(divis_by(10, 2))
        self.assertFalse(divis_by(10, 3))
        # self.assertTrue(divis_by(10, 3))

if __name__=="__main__":
    unittest.main()
'''