# PyLib

## Description

Tool intended to take in a ISBN ID and a preset genre to build a collection of 
books in a personal library. Purpose being to added wanted metadata to books in 
a collection that is not also imported over with a book's ISBN, in a user 
friendly, and customizable too.

## Features

- Customization of collections
- Future extensibility
- Standalone tool, no user account necessary
- Use as a module for Python tooling

## Requirement

- Python3.X or newer (to be filled in later)
- TBD

## Usage

## Author

## What is the project?

- I was a program that builds a user collection of books via user input, stores 
  those in books in libraries that can be saved for persistent sessions

## What is the minimal viable product?

1. Start the program (most basic would by via `python3 main.py`)
2. Program takes in user input in the form of ISBN ID
3. Scraps a DB API to gather metadata about the book into a collection
4. Ability to get info on the persistent/stored collection of books

## What are the nice have to haves?

- GUI interface for non-technical users
  - Plan what the GUI should do, thus the features needed for minimal use
- Standalone application also for non-technical users
  - More difficult for cross-platform
- Ability to looks and filter a collection by various metadata
- Additional metadata that can be entered about an entry alongside the ISBN's
meta data
- Ability to create multiple collections or sub-collections (or just straight 
  categories in a greater collection for things like wishlists, read, to-read, 
  ratings, etc for entries)
- Output a collection to another format like CSV or something

## When is the project compelete

- Suppose when the MVP, filtering, and multiple collections options are atleast 
  implemented

## Current Workflow

### TODO

1. Get a window on the screen (need to learn to do this)
2. Learn how to get metadata about a book via ISBN
  - What kind of data do I get back? How do I want to store what I get back?
    - How do programs load persistent data? Write to a file and load that file 
      whenever the program starts up?
3. Get user input via GUI entry (subwindows in our windowed app that takes entry 
and then send it to some function that gets metadata on the entry?)

### DOING

1. Working on how to get a screen to showup in Python on startup (was going to 
use tkinter, but for somehting more modern looking when with PySide6)
    - Plan out basic UI
2. Figure out how to add image items or QImage items to a Widget

### DONE

### BUGS/NOTSURE

### Attributions

 Default Book Icon Image: <a href="https://www.flaticon.com/free-icons/reading" 
 title="reading icons">Reading icons created by meaicon - Flaticon</a>
