#!/usr/bin/env python3
"""
ContentMorph Environment Checker
Checks system requirements and optional dependencies
"""

import sys
import subprocess
from pathlib import Path


def check_python_version():
    """Check Python version."""
    version = sys.version_info
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")

    if version.major >= 3 and version.minor >= 9:
        print("  ✅ Python 3.9+ requirement met")
        return True
    else:
        print("  ❌ Python 3.9+ required")
        return False


def check_module(module_name, optional=True):
    """Check if a module is available."""
    try:
        __import__(module_name)
        print(f"  ✅ {module_name}")
        return True
    except ImportError:
        status = "⚠️ " if optional else "❌"
        print(f"  {status} {module_name} {'(optional)' if optional else '(required)'}")
        return optional


def check_ollama():
    """Check if Ollama is installed and running."""
    try:
        result = subprocess.run(
            ['which', 'ollama'],
            capture_output=True,
            text=True
        )
        if result.returncode == 0:
            print("  ✅ Ollama binary found")

            result = subprocess.run(
                ['ollama', 'list'],
                capture_output=True,
                text=True,
                timeout=10
            )
            if result.returncode == 0:
                print("  ✅ Ollama server is running")
                print("\n  Available models:")
                for line in result.stdout.strip().split('\n')[1:]:
                    if line.strip():
                        print(f"    • {line.split()[0]}")
                return True
            else:
                print("  ⚠️  Ollama installed but server not running")
                print("     Start with: ollama serve")
                return False
        else:
            print("  ⚠️  Ollama not installed (optional)")
            print("     Install from: https://ollama.com")
            return False
    except Exception as e:
        print(f"  ⚠️  Could not check Ollama: {e}")
        return False


def check_internet():
    """Check internet connectivity."""
    import urllib.request
    try:
        urllib.request.urlopen('https://github.com', timeout=5)
        print("  ✅ Internet connection available")
        return True
    except Exception:
        print("  ⚠️  No internet connection (URL fetching will not work)")
        return False


def check_file_permissions():
    """Check file system permissions."""
    test_paths = [
        Path.cwd(),
        Path.home(),
        Path('/tmp') if Path('/tmp').exists() else None
    ]

    writable = []
    for path in test_paths:
        if path and path.exists():
            try:
                test_file = path / '.contentmorph_test'
                test_file.touch()
                test_file.unlink()
                writable.append(str(path))
            except Exception:
                pass

    if writable:
        print(f"  ✅ Write access to: {', '.join(writable[:2])}")
        return True
    else:
        print("  ⚠️  Limited write access")
        return False


def main():
    print("=" * 50)
    print("ContentMorph Environment Checker")
    print("=" * 50)
    print()

    checks = []

    print("1. Python Version")
    checks.append(check_python_version())
    print()

    print("2. Standard Library Modules")
    required_modules = ['argparse', 'json', 're', 'sys', 'urllib', 'pathlib', 'html']
    for module in required_modules:
        checks.append(check_module(module, optional=False))
    print()

    print("3. Ollama (Optional - for AI features)")
    check_ollama()
    print()

    print("4. Internet Connectivity")
    check_internet()
    print()

    print("5. File System Permissions")
    check_file_permissions()
    print()

    print("=" * 50)
    if all(checks):
        print("✅ All required checks passed!")
        print("   ContentMorph is ready to use.")
    else:
        print("⚠️  Some checks failed.")
        print("   ContentMorph will work with limited functionality.")
    print("=" * 50)

    return 0 if all(checks) else 1


if __name__ == '__main__':
    sys.exit(main())
