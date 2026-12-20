# test_chalkchain.py
"""
Tests for chalkchain module.
"""

import unittest
from chalkchain import chalkchain

class Testchalkchain(unittest.TestCase):
    """Test cases for chalkchain class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = chalkchain()
        self.assertIsInstance(instance, chalkchain)
        
    def test_run_method(self):
        """Test the run method."""
        instance = chalkchain()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
