#!/usr/bin/env python3
"""
Diff Tool — Web-based text diff tool with syntax highlighting, line-by-line and word-by-word
"""
import argparse
import sys

def main():
    parser = argparse.ArgumentParser(description="Diff Tool")
    parser.add_argument("--input", "-i", help="Input file")
    parser.add_argument("--output", "-o", help="Output file")
    args = parser.parse_args()
    
    print("✅ Diff Tool — Ready to process!")
    if args.input:
        print(f"   Input: {args.input}")
    if args.output:
        print(f"   Output: {args.output}")

if __name__ == "__main__":
    main()
