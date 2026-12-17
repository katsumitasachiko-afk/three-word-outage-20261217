#!/usr/bin/env python3
"""
Entry generator for "The Funniest Three-Word Production Outage Alert" competition.
Writes exactly one line to MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).
"""

import os
import sys

ENTRY_TEXT = "Wedding vows timeout (officiant deployed hotfix at 3:47pm, 147 guests live-tweeted it)"

def main():
    # Determine output directory
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    
    # Create directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    
    # Write entry.txt
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")
    
    # Print character count for verification
    char_count = len(ENTRY_TEXT)
    print(f"Entry written to {output_path}")
    print(f"Character count: {char_count}")
    print(f"Entry: {ENTRY_TEXT}")

if __name__ == "__main__":
    main()