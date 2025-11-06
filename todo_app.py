import streamlit as st
import json
import os
from datetime import datetime
from typing import List, Dict

# File path for the JSON database
DB_FILE = "todos.json"


def load_todos() -> List[Dict]:
    """Load todos from JSON file."""
    if not os.path.exists(DB_FILE):
        return []

    try:
        with open(DB_FILE, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []


def save_todos(todos: List[Dict]) -> None:
    """Save todos to JSON file."""
    with open(DB_FILE, 'w') as f:
        json.dump(todos, f, indent=2)


def add_todo(task: str) -> None:
    """Add a new todo to the list."""
    todos = load_todos()
    new_todo = {
        "id": len(todos) + 1,
        "task": task,
        "completed": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    todos.append(new_todo)
    save_todos(todos)


def toggle_todo(todo_id: int) -> None:
    """Toggle the completed status of a todo."""
    todos = load_todos()
    for todo in todos:
        if todo["id"] == todo_id:
            todo["completed"] = not todo["completed"]
            break
    save_todos(todos)


def delete_todo(todo_id: int) -> None:
    """Delete a todo from the list."""
    todos = load_todos()
    todos = [todo for todo in todos if todo["id"] != todo_id]
    save_todos(todos)


def main():
    st.set_page_config(page_title="Todo List App", page_icon="✅", layout="wide")

    st.title("📝 Todo List App")
    st.markdown("---")

    # Add new todo section
    st.subheader("Add New Todo")
    col1, col2 = st.columns([4, 1])

    with col1:
        new_task = st.text_input("Enter a new task", key="new_task", label_visibility="collapsed", placeholder="What needs to be done?")

    with col2:
        if st.button("Add", type="primary", use_container_width=True):
            if new_task.strip():
                add_todo(new_task)
                st.rerun()
            else:
                st.warning("Please enter a task!")

    st.markdown("---")

    # Display todos
    todos = load_todos()

    if not todos:
        st.info("No todos yet! Add one above to get started.")
    else:
        # Separate completed and active todos
        active_todos = [todo for todo in todos if not todo["completed"]]
        completed_todos = [todo for todo in todos if todo["completed"]]

        # Display active todos
        if active_todos:
            st.subheader(f"📋 Active Tasks ({len(active_todos)})")
            for todo in active_todos:
                col1, col2, col3 = st.columns([0.5, 4, 1])

                with col1:
                    if st.button("✓", key=f"complete_{todo['id']}", help="Mark as complete"):
                        toggle_todo(todo['id'])
                        st.rerun()

                with col2:
                    st.markdown(f"**{todo['task']}**")
                    st.caption(f"Created: {todo['created_at']}")

                with col3:
                    if st.button("🗑️", key=f"delete_{todo['id']}", help="Delete task"):
                        delete_todo(todo['id'])
                        st.rerun()

                st.markdown("---")

        # Display completed todos
        if completed_todos:
            st.subheader(f"✅ Completed Tasks ({len(completed_todos)})")
            for todo in completed_todos:
                col1, col2, col3 = st.columns([0.5, 4, 1])

                with col1:
                    if st.button("↺", key=f"uncomplete_{todo['id']}", help="Mark as active"):
                        toggle_todo(todo['id'])
                        st.rerun()

                with col2:
                    st.markdown(f"~~{todo['task']}~~")
                    st.caption(f"Created: {todo['created_at']}")

                with col3:
                    if st.button("🗑️", key=f"delete_completed_{todo['id']}", help="Delete task"):
                        delete_todo(todo['id'])
                        st.rerun()

                st.markdown("---")

    # Stats section
    if todos:
        st.sidebar.header("📊 Statistics")
        total = len(todos)
        completed = len([t for t in todos if t["completed"]])
        active = total - completed

        st.sidebar.metric("Total Tasks", total)
        st.sidebar.metric("Active Tasks", active)
        st.sidebar.metric("Completed Tasks", completed)

        if total > 0:
            completion_rate = (completed / total) * 100
            st.sidebar.progress(completion_rate / 100)
            st.sidebar.caption(f"Completion Rate: {completion_rate:.1f}%")


if __name__ == "__main__":
    main()
