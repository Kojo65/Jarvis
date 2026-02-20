#!/usr/bin/env python3
"""
Quick Start Script - Run this to install and start JARVIS
"""

import os
import sys
import subprocess
import platform

def install_dependencies():
    """Install required packages"""
    print("📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed!")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        if platform.system() == "Windows":
            print("\n⚠️  Try installing pyaudio manually:")
            print("   pip install pipwin")
            print("   pipwin install pyaudio")
        return False

def setup_env():
    """Setup environment file"""
    print("\n🔧 Setting up configuration...")
    if not os.path.exists(".env"):
        try:
            with open(".env.example", "r") as src:
                with open(".env", "w") as dst:
                    dst.write(src.read())
            print("✅ Created .env file")
            print("⚠️  Please edit .env and add your API key")
        except Exception as e:
            print(f"❌ Error creating .env: {e}")
    else:
        print("✅ .env already exists")

def verify_setup():
    """Verify all modules are installed"""
    print("\n✓ Verifying setup...")
    try:
        import pyttsx3
        import speech_recognition
        import requests
        from dotenv import load_dotenv
        print("✅ All modules verified!")
        return True
    except ImportError as e:
        print(f"❌ Missing module: {e}")
        return False

def main():
    print("\n" + "="*50)
    print("   JARVIS AI - Quick Start")
    print("="*50)
    
    # Install dependencies
    if not install_dependencies():
        print("\n⚠️  Some dependencies may be missing. Continuing anyway...")
    
    # Setup environment
    setup_env()
    
    # Verify setup
    if not verify_setup():
        print("\n❌ Setup verification failed!")
        print("Please check the README.md for troubleshooting")
        sys.exit(1)
    
    # Ready to start
    print("\n" + "="*50)
    print("✅ Setup Complete!")
    print("="*50)
    print("\nYou can now run JARVIS:")
    print("   python jarvis.py")
    print("\nOr on this terminal:")
    
    try:
        input("\nPress Enter to start JARVIS...")
        print("\nStarting JARVIS...\n")
        os.system("python jarvis.py")
    except KeyboardInterrupt:
        print("\n\nSetup complete. Run 'python jarvis.py' to start JARVIS")

if __name__ == "__main__":
    main()
