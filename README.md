# Todo List App 📝

A simple and elegant todo list application built with Streamlit and JSON file storage.

## Features

- ✅ Add new tasks
- ✓ Mark tasks as complete
- 🗑️ Delete tasks
- ↺ Restore completed tasks to active
- 📊 View statistics and completion rate
- 💾 Persistent storage using JSON file

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Run the Streamlit app:
```bash
streamlit run todo_app.py
```

2. The app will open in your default web browser at `http://localhost:8501`

3. Start adding your todos!

## Data Storage

All todos are stored in a `todos.json` file in the same directory as the app. This file is created automatically when you add your first todo.

## How It Works

- **Add a task**: Type your task in the input field and click "Add"
- **Complete a task**: Click the ✓ button next to an active task
- **Restore a task**: Click the ↺ button next to a completed task
- **Delete a task**: Click the 🗑️ button next to any task
- **View stats**: Check the sidebar for task statistics and completion rate
