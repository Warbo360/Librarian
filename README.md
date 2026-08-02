# Librarian

A Python based book and library management tool through the **PySide6** library.

## Features

- **Grid Based Book Thumbnail Layout**: View book collections as custom image 
  files represented as visual thumbnails in a grid view.
- **Persistent Sessions**: The application will autosave into JSON on addition 
  of books and libraries as well as their removal.
- **Book Details Viewer**: The application allows to view the input metadata of 
  books added to libraries.
- **MVVM Architecture for Future Extensibility**: Model-View-Model View 
  architecture allow for additional features to be added in the future 
  potentially painlessly with a separation of functionality between UI and core 
  logic.

## Quick Start

- This project makes use of [uv](https://docs.astral.sh/uv/) for creation of the 
  virtual environment and dependencies.

### 1. Clone the repo and run the application

```bash
git clone https://github.com/Warbo360/Librarian
cd Librarian
uv run main.py
```                                          

### Project Context

- This was made in an effort to make a GUI based application for the first time 
  for myself, if you have comments on the project anything would be appreciated 
  so I can keep learning :)
- Also made as one of the personal projects through 
  [boot.dev](https://www.boot.dev/) and their Back-end Developer Path.

### Attributions

 - Default Book Icon Image: <a 
   href="https://www.flaticon.com/free-icons/reading" title="reading 
   icons">Reading icons created by meaicon - Flaticon</a>
 - [**PySide6**](https://doc.qt.io/qtforpython-6/index.html)
