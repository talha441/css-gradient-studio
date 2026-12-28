import unittest,sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(__file__)))
from gradient import gradient
class T(unittest.TestCase):
 def test_css(self):self.assertIn('linear-gradient(90deg',gradient(['#000','#fff'],90)['css'])
if __name__=='__main__':unittest.main()
