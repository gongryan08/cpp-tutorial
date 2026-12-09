import streamlit as st
def run():
    st.title("C++ Tutorial")
    st.set_page_config(page_title="C++ Tutorial", page_icon=":snake:", layout="wide")
    st.markdown("""
## Welcome to the C++ Web Tutorial!

This tutorial is designed to help you learn C++ programming in an interactive way. 

You can navigate through the lessons using the sidebar on the left and the "Prev" and "Next" buttons at the bottom of each lesson.

There will be code examples and exercises for you to try out, so make sure to follow along and practice as you go.

Happy coding!

Code will be formatted like this:
```cpp
#include <iostream>
int main() {
    std::cout << "Hello, World!" << std::endl;
    return 0;
}
```
    """)