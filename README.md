# Text Analyzer

A simple Python script that reads a text file and returns word statistics.

## Why I built this

I built this while finishing the second course of Python for Everybody 
(University of Michigan) to practice working with files, loops, dictionaries, 
and string methods all in one project. I wanted to go beyond the course 
exercises and build something that combined everything I had learned so far.

The sample text I used is my own LinkedIn post about finishing the first 
course of the specialization.

## How to run

```bash
python text_analyzer.py
```

The script reads from `sample.txt` in the same folder.

## What it does

- Counts total words in the text
- Counts unique words
- Calculates average word length
- Finds the longest word
- Finds the most used word

## Concepts practiced

- File I/O with `open()`
- Nested for loops
- String methods (`split()`, `strip()`, `len()`)
- Dictionaries with `.get()` for counting
- Maximum search pattern with `None` initialization
- f-strings for formatted output

## Author

Fabricio Freda — built while taking the second course of Python for Everybody 
on Coursera (2026).