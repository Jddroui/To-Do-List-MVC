# To-Do List App (Python MVC)

## Overview
This is a command-line to-do list application built using the MVC design pattern. 
Users can add tasks, delete tasks, mark tasks as complete, and view all tasks.

## Features
- Add new tasks
- Delete existing tasks
- Mark tasks as completed
- View task list
- Simple text-based interface

## Project Structure
The project follows the MVC pattern:

- **models/**
  - `task.py` – Defines the Task class
  - `taskList.py` – Stores and manages Task objects

- **views/**
  - `menu.py` – Displays menu options
  - `addTask.py`, `deleteTask.py`, `completeTask.py`, `viewTasks.py` – Handle user input and output

- **controllers/**
  - `taskController.py` – Coordinates actions between models and views

- **main.py**
  - Entry point of the program

## How to Run
1. Install Python 3.
2. Clone or download this repository.
3. Navigate into the project folder.
4. Run:
