#!/usr/bin/env python3
"""
Image Setup Helper for Portfolio
This will guide you to add screenshots manually
"""

import os

print("=" * 60)
print("📸 PORTFOLIO IMAGE SETUP HELPER")
print("=" * 60)
print()

images_dir = "/home/sama/Desktop/portfolio/images"

print("Current images folder:", images_dir)
print()

print("STEP-BY-STEP INSTRUCTIONS:")
print("-" * 60)
print()

print("1️⃣  TAKE SCREENSHOT OF COUNTRIES APP:")
print("   • Open: https://my-coun.netlify.app/")
print("   • Press: PrtScn (Print Screen) key")
print("   • Or use: Applications → Screenshot")
print("   • Save as: countries-app.png")
print(f"   • Location: {images_dir}/countries-app.png")
print()

print("2️⃣  TAKE SCREENSHOT OF CHARITY APP:")
print("   • Open: https://charityclause.netlify.app/")
print("   • Press: PrtScn (Print Screen) key")
print("   • Or use: Applications → Screenshot")
print("   • Save as: charity-app.png")
print(f"   • Location: {images_dir}/charity-app.png")
print()

print("=" * 60)
print("ALTERNATIVE: Use Browser Screenshot Tool")
print("=" * 60)
print()
print("Firefox:")
print("  1. Open the website")
print("  2. Press F12 (Developer Tools)")
print("  3. Press Ctrl+Shift+P")
print("  4. Type: 'screenshot'")
print("  5. Click: 'Take a screenshot' or 'Capture full page'")
print("  6. Rename and move to images folder")
print()

print("Chrome/Chromium:")
print("  1. Open the website")
print("  2. Press F12 (Developer Tools)")
print("  3. Press Ctrl+Shift+P")
print("  4. Type: 'screenshot'")
print("  5. Click: 'Capture full size screenshot'")
print("  6. Rename and move to images folder")
print()

print("=" * 60)
print("Need to open the websites?")
response = input("Type 'y' to open both websites in browser: ").lower()

if response == 'y':
    print("\n🌐 Opening websites...")
    os.system("xdg-open https://my-coun.netlify.app/ &")
    os.system("sleep 2")
    os.system("xdg-open https://charityclause.netlify.app/ &")
    print("✅ Websites opened! Now take screenshots and save them.")
else:
    print("\n📝 Manual steps:")
    print("   1. Open browser manually")
    print("   2. Visit the URLs above")
    print("   3. Take screenshots")
    print("   4. Save in the images folder")

print("\n" + "=" * 60)
print("✨ Once images are saved, refresh your portfolio browser!")
print("=" * 60)
