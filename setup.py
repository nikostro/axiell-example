#!/usr/bin/env python3
"""
Setup script for Axiell Collections Support Assistant
"""

import subprocess
import sys
import os

def install_dependencies():
    """Install required Python packages"""
    print("📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def create_env_file():
    """Create .env file if it doesn't exist"""
    env_file = ".env"
    if os.path.exists(env_file):
        print(f"📝 {env_file} already exists")
        return True
    
    print("🔑 Creating .env file...")
    try:
        with open(env_file, "w") as f:
            f.write("# Axiell Collections Support Assistant Environment Configuration\n")
            f.write("# Choose either OpenRouter (recommended) or OpenAI\n\n")
            f.write("# OpenRouter Configuration (recommended for GPT-4.1)\n")
            f.write("OPENROUTER_API_KEY=your_openrouter_api_key_here\n")
            f.write("OPENROUTER_MODEL=openai/gpt-4.1\n")
            f.write("OPENROUTER_MAX_TOKENS=1000\n")
            f.write("OPENROUTER_TEMPERATURE=0.7\n\n")
            f.write("# OpenAI Configuration (fallback)\n")
            f.write("OPENAI_API_KEY=your_openai_api_key_here\n")
            f.write("OPENAI_MODEL=gpt-4\n")
            f.write("OPENAI_MAX_TOKENS=1000\n")
            f.write("OPENAI_TEMPERATURE=0.7\n")
        
        print(f"✅ Created {env_file}")
        print("⚠️  Please edit .env and add your actual OpenAI API key")
        return True
    except Exception as e:
        print(f"❌ Failed to create {env_file}: {e}")
        return False

def validate_setup():
    """Validate that the setup is complete"""
    print("🔍 Validating setup...")
    
    # Check if .env exists
    if not os.path.exists(".env"):
        print("❌ .env file not found")
        return False
    
    # Check if dependencies are installed
    try:
        import streamlit
        import openai
        import dotenv
        import requests
        print("✅ All required packages are available")
        return True
    except ImportError as e:
        print(f"❌ Missing package: {e}")
        return False

def main():
    """Main setup function"""
    print("🏛️ Axiell Collections Support Assistant Setup")
    print("=" * 50)
    
    # Install dependencies
    if not install_dependencies():
        print("❌ Setup failed during dependency installation")
        return False
    
    # Create .env file
    if not create_env_file():
        print("❌ Setup failed during environment file creation")
        return False
    
    # Validate setup
    if not validate_setup():
        print("❌ Setup validation failed")
        return False
    
    print("\n🎉 Setup completed successfully!")
    print("\nNext steps:")
    print("1. Edit .env file and add your OpenAI API key")
    print("2. Run: streamlit run app.py")
    print("3. Open your browser to http://localhost:8501")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
