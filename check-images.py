#!/usr/bin/env python3
"""Checks that every photo the website expects is present in the images/ folder.
Run from this folder:   python3 check-images.py
"""
import os, sys
root = os.path.dirname(os.path.abspath(__file__))
need = [l.strip() for l in open(os.path.join(root, "images", "_images-needed.csv")).read().splitlines()[1:] if l.strip()]
missing = [p for p in need if not os.path.isfile(os.path.join(root, "images", p))]
print("Photos expected: %d | found: %d | missing: %d" % (len(need), len(need) - len(missing), len(missing)))
for p in missing: print("  MISSING:", p)
sys.exit(1 if missing else 0)
