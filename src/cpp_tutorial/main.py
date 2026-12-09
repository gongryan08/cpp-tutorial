import importlib
import streamlit as st
from pathlib import Path

# Automatically counts all lesson_*.py files in the same folder as this file
lesson_files = sorted(
    Path(__file__).parent.glob("lesson_*.py"),
    key=lambda p: int(p.stem.split("_")[1]),
)
LESSON_NUMS = len(lesson_files)


def main():
    # 1. Build the ordered list of (Display Title, Full Module Path)
    pages = [("Home", "src.cpp_tutorial.home")]
    for i in range(1, LESSON_NUMS + 1):
        pages.append((f"Lesson {i}", f"src.cpp_tutorial.lesson_{i}"))

    # 2. Track the current page index in session_state
    if "page_idx" not in st.session_state:
        st.session_state.page_idx = 0

    # 3. Sync sidebar radio button with session_state
    titles = [title for title, _ in pages]
    selected_title = st.sidebar.radio(
        "Navigation",
        titles,
        index=st.session_state.page_idx,
    )
    st.session_state.page_idx = titles.index(selected_title)

    # 4. Dynamically import and run the active page
    _, module_name = pages[st.session_state.page_idx]
    module = importlib.import_module(module_name)
    module.run()

    st.divider()

    # 5. Prev and Next buttons at the bottom
    col_prev, _, col_next = st.columns([1, 4, 1])

    with col_prev:
        if st.button("⬅️ Prev", disabled=(st.session_state.page_idx == 0)):
            st.session_state.page_idx -= 1
            st.rerun()

    with col_next:
        if st.button("Next ➡️", disabled=(st.session_state.page_idx == len(pages) - 1)):
            st.session_state.page_idx += 1
            st.rerun()


if __name__ == "__main__":
    main()
