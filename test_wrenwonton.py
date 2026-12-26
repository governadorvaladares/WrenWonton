# test_wrenwonton.py
"""
Tests for WrenWonton module.
"""

import unittest
from wrenwonton import WrenWonton

class TestWrenWonton(unittest.TestCase):
    """Test cases for WrenWonton class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = WrenWonton()
        self.assertIsInstance(instance, WrenWonton)
        
    def test_run_method(self):
        """Test the run method."""
        instance = WrenWonton()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
