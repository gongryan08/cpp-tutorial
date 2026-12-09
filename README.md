# C++ Web Tutorial

An interactive web-based C++ tutorial built with [Streamlit](https://streamlit.io). It dynamically loads lesson modules and provides sidebar navigation alongside **Prev** / **Next** page controls.

## Project Structure

```text
.
├── main.py                     # Root entry point
└── src/
    └── cpp_tutorial/
        ├── __init__.py
        ├── main.py             # Navigation & dynamic lesson loader
        ├── home.py             # Welcome page
        ├── lesson_1.py         # Lesson 1: Intro to C++
        └── lesson_2.py         # Lesson 2: Compiler Setup
```

## Getting Started

1. **Install dependencies:**
   ```bash
   pip install streamlit
   ```

2. **Run the app:**
   ```bash
   streamlit run main.py
   ```

## Adding New Lessons

Lessons are detected automatically. To add a new lesson:
1. Create a file named `lesson_<number>.py` inside `src/cpp_tutorial/` (e.g., `lesson_3.py`).
2. Define a `run()` function inside the file containing your Streamlit page content:
   ```python
   import streamlit as st

   def run():
       st.title("Lesson 3: Variables & Data Types")
       st.markdown("Your lesson content here...")
   ```
3. Restart or refresh the app—the new lesson will appear in the navigation automatically.
