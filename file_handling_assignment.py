#!/usr/bin/env python3
"""file_handling_assignment.py
Interactive script for:
1) File Read & Write Challenge
2) Error Handling Lab
"""

import os
import re
import sys

def clean_line(line):
    # Remove leading/trailing whitespace, collapse multiple spaces into one
    line = line.strip()
    # Replace multiple whitespace with single space
    return re.sub(r"\s+", " ", line)

def transform_text(text, mode):
    # Modes: 1-clean (strip & remove blank lines), 2-uppercase, 3-lowercase, 4-title case
    lines = text.splitlines()
    if mode == '1':
        cleaned = [clean_line(l) for l in lines]
        # remove empty lines after cleaning
        cleaned = [l for l in cleaned if l != ""]
        return "\n".join(cleaned)
    elif mode == '2':
        return text.upper()
    elif mode == '3':
        return text.lower()
    elif mode == '4':
        return text.title()
    else:
        return text  # default: no change

def read_file(path):
    # Try to read with utf-8 first; let the caller handle exceptions
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

def safe_read_with_fallback(path):
    # Try utf-8 first; if it fails due to decoding, try latin-1 as a fallback.
    try:
        return read_file(path)
    except UnicodeDecodeError:
        with open(path, 'r', encoding='latin-1', errors='replace') as f:
            return f.read()

def write_file(path, content):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

def run_read_write_challenge():
    print('\n--- Read & Write Challenge ---')
    while True:
        infile = input("Enter the input filename (press Enter to use sample.txt): ").strip() or "sample.txt"
        if not infile:
            infile = "sample.txt"
        if not os.path.exists(infile):
            print(f"File not found: {infile}") 
            try_again = input("Try another filename? (y/n): ").strip().lower() or 'y'
            if try_again != 'y':
                return
            continue
        try:
            # attempt to read using safe reader (with fallback)
            content = safe_read_with_fallback(infile)
        except PermissionError:
            print(f"Permission denied when trying to read: {infile}")
            return
        except Exception as e:
            print(f"Unexpected error reading file: {e}")
            return

        print("Choose a transformation to create the modified file:")
        print("  1) Clean: strip whitespace & remove blank lines (recommended)")
        print("  2) Uppercase: convert all text to UPPERCASE")
        print("  3) Lowercase: convert all text to lowercase")
        print("  4) Title Case: convert to Title Case")
        mode = input("Enter 1/2/3/4 (default 1): ").strip() or '1'

        out_default = os.path.splitext(infile)[0] + "_modified.txt"
        outfile = input(f"Enter output filename (press Enter to use {out_default}): ").strip() or out_default

        try:
            new_text = transform_text(content, mode)
            write_file(outfile, new_text)
            print(f"Modified file written to: {outfile}")
            print(f"Original size: {len(content)} characters; New size: {len(new_text)} characters")
        except PermissionError:
            print(f"Permission denied when trying to write: {outfile}")
        except Exception as e:
            print(f"Unexpected error writing file: {e}")
        break

def run_error_handling_lab():
    print('\n--- Error Handling Lab ---')
    while True:
        fname = input("Enter a filename to preview (press Enter to use sample.txt): ").strip() or "sample.txt"
        try:
            with open(fname, 'r', encoding='utf-8') as f:
                n = input("How many lines would you like to preview? (default 5): ").strip()
                try:
                    n = int(n) if n else 5
                except ValueError:
                    n = 5
                print(f"\nFirst {n} lines of {fname}:\n" + '-'*30)
                for i in range(n):
                    line = f.readline()
                    if not line:
                        break
                    print(line.rstrip('\n'))
                print('-'*30 + '\n')
                return
        except FileNotFoundError:
            print(f"Error: File not found: {fname}")
            retry = input("Try again? (y/n): ").strip().lower() or 'y'
            if retry != 'y':
                return
            continue
        except PermissionError:
            print(f"Error: Permission denied when trying to open: {fname}")
            return
        except UnicodeDecodeError:
            print("Error: Could not decode the file using utf-8. Trying a fallback to print safely...")
            try:
                with open(fname, 'r', encoding='latin-1', errors='replace') as f:
                    for i, line in enumerate(f):
                        if i >= 5:
                            break
                        print(line.rstrip('\n'))
                return
            except Exception as e:
                print(f"Unexpected error: {e}")
                return
        except Exception as e:
            print(f"Unexpected error: {e}")
            return

def main():
    print("File Handling & Exception Handling — Assignment Helper") 
    while True:
        print('\nMenu:')
        print('  1) File Read & Write Challenge (read file -> write modified file)')
        print('  2) Error Handling Lab (prompt for filename, show preview with error handling)')
        print('  q) Quit')
        choice = input('Choose 1/2/q: ').strip().lower()
        if choice == '1':
            run_read_write_challenge()
        elif choice == '2':
            run_error_handling_lab()
        elif choice == 'q':
            print('Goodbye!')
            break
        else:
            print('Please choose 1, 2, or q.')

if __name__ == '__main__':
    main()
