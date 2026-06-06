#!/usr/bin/env python3
"""
Test runner for Gym Management System
Run all tests and generate coverage report
"""

import unittest
import sys
import os
from io import StringIO

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def run_test_suite():
    """Run all test suites"""
    # Discover and run all tests
    loader = unittest.TestLoader()
    start_dir = os.path.join(os.path.dirname(__file__), 'tests')
    suite = loader.discover(start_dir, pattern='test_*.py')
    
    # Create test runner with detailed output
    stream = StringIO()
    runner = unittest.TextTestRunner(
        stream=stream,
        verbosity=2,
        descriptions=True,
        failfast=False
    )
    
    # Run tests
    print("Running Gym Management System Tests...")
    print("=" * 60)
    
    result = runner.run(suite)
    
    # Print results
    output = stream.getvalue()
    print(output)
    
    # Summary
    print("=" * 60)
    print(f"Tests run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print(f"Skipped: {len(result.skipped) if hasattr(result, 'skipped') else 0}")
    
    if result.wasSuccessful():
        print("\nAll tests passed!")
        return 0
    else:
        print("\nSome tests failed!")
        
        # Print failure details
        if result.failures:
            print("\n--- FAILURES ---")
            for test, traceback in result.failures:
                print(f"\nFAIL: {test}")
                print(traceback)
        
        if result.errors:
            print("\n--- ERRORS ---")
            for test, traceback in result.errors:
                print(f"\nERROR: {test}")
                print(traceback)
        
        return 1

def run_specific_test(test_module):
    """Run a specific test module"""
    try:
        # Import the test module
        module = __import__(f'tests.{test_module}', fromlist=[test_module])
        
        # Create test suite
        loader = unittest.TestLoader()
        suite = loader.loadTestsFromModule(module)
        
        # Run tests
        runner = unittest.TextTestRunner(verbosity=2)
        result = runner.run(suite)
        
        return 0 if result.wasSuccessful() else 1
        
    except ImportError as e:
        print(f"Error: Could not import test module '{test_module}': {e}")
        return 1

def main():
    """Main entry point"""
    if len(sys.argv) > 1:
        # Run specific test module
        test_module = sys.argv[1]
        return run_specific_test(test_module)
    else:
        # Run all tests
        return run_test_suite()

if __name__ == '__main__':
    sys.exit(main())
