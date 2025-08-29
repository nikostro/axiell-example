#!/usr/bin/env python3
"""
Test script to verify context file loading
"""

import os
import sys

def test_context_files_exist():
    """Test that context files exist"""
    print("🧪 Testing Context Files...")
    
    context_files = [
        "context/axiell.txt",
        "context/axiell-intelligence.txt"
    ]
    
    for file_path in context_files:
        if os.path.exists(file_path):
            print(f"  ✅ {file_path} exists")
        else:
            print(f"  ❌ {file_path} not found")
            return False
    
    return True

def test_context_file_content():
    """Test that context files have content"""
    print("\n🧪 Testing Context File Content...")
    
    try:
        # Test axiell.txt
        with open("context/axiell.txt", "r", encoding="utf-8") as f:
            axiell_content = f.read().strip()
        
        if len(axiell_content) > 100:
            print(f"  ✅ axiell.txt has content ({len(axiell_content)} characters)")
        else:
            print(f"  ❌ axiell.txt content too short ({len(axiell_content)} characters)")
            return False
        
        # Test axiell-intelligence.txt
        with open("context/axiell-intelligence.txt", "r", encoding="utf-8") as f:
            intelligence_content = f.read().strip()
        
        if len(intelligence_content) > 100:
            print(f"  ✅ axiell-intelligence.txt has content ({len(intelligence_content)} characters)")
        else:
            print(f"  ❌ axiell-intelligence.txt content too short ({len(intelligence_content)} characters)")
            return False
        
        return True
        
    except Exception as e:
        print(f"  ❌ Error reading context files: {e}")
        return False

def test_context_generation():
    """Test that context is generated correctly"""
    print("\n🧪 Testing Context Generation...")
    
    try:
        import app
        
        context = app.get_axiell_context()
        
        # Check required sections
        required_sections = [
            "You are a customer support assistant at Axiell",
            "About Axiell:",
            "About Axiell Intelligence:",
            "Axiell Collections"
        ]
        
        for section in required_sections:
            if section in context:
                print(f"  ✅ Found: {section}")
            else:
                print(f"  ❌ Missing: {section}")
                return False
        
        # Check context length
        if len(context) > 1000:
            print(f"  ✅ Context is substantial ({len(context)} characters)")
        else:
            print(f"  ❌ Context too short ({len(context)} characters)")
            return False
        
        return True
        
    except Exception as e:
        print(f"  ❌ Error generating context: {e}")
        return False

def main():
    """Run all context tests"""
    print("🏛️ Axiell Context Test Suite")
    print("=" * 50)
    
    tests = [
        test_context_files_exist,
        test_context_file_content,
        test_context_generation
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
            print()
        except Exception as e:
            print(f"  ❌ Test crashed: {e}")
            print()
    
    print("=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All context tests passed!")
        print("✅ Context files are loaded correctly")
        print("✅ Context generation is working")
        return True
    else:
        print("❌ Some context tests failed")
        print("🔧 Check the context files and app configuration")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
