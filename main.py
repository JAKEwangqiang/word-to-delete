#!/usr/bin/env python3
"""The Word You'd Delete From the Dictionary — entry.

The line is the entry's title on make.fun (one word, at most 77 characters).
Running this prints it.
"""
LINE = "Oversharing."

def word():
    """Return the word to delete."""
    return LINE

def main():
    print(word())

if __name__ == "__main__":
    main()
