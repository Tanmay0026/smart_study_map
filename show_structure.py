#!/usr/bin/env python3
"""
Script to display the Smart Study Map project structure
"""

import os

def show_structure(directory=".", prefix="", max_depth=3, current_depth=0):
    """Recursively display directory structure"""
    if current_depth >= max_depth:
        return
    
    try:
        items = sorted(os.listdir(directory))
        for i, item in enumerate(items):
            if item.startswith('.'):
                continue
                
            item_path = os.path.join(directory, item)
            is_last = i == len(items) - 1
            
            current_prefix = "└── " if is_last else "├── "
            print(f"{prefix}{current_prefix}{item}")
            
            if os.path.isdir(item_path) and current_depth < max_depth - 1:
                next_prefix = prefix + ("    " if is_last else "│   ")
                show_structure(item_path, next_prefix, max_depth, current_depth + 1)
                
    except PermissionError:
        print(f"{prefix}└── [Permission Denied]")

def main():
    print("📁 Smart Study Map Project Structure")
    print("=" * 50)
    show_structure()
    print("\n🎯 Project is ready to run!")
    print("\nTo start the project:")
    print("1. cd smart_study_map")
    print("2. python -m venv venv")
    print("3. source venv/bin/activate  # On Mac/Linux")
    print("   venv\\Scripts\\activate     # On Windows")
    print("4. pip install -r requirements.txt")
    print("5. python start_backend.py")
    print("6. streamlit run frontend/streamlit_user.py")
    print("7. streamlit run streamlit_admin.py")

if __name__ == "__main__":
    main()
