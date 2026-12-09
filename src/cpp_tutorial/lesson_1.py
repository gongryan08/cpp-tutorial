import streamlit as st
def run():
    st.title("Lesson 1: Intro to C++")
    st.markdown("""
C++ is a powerful programming language that is widely used for system/software development, game development, and in performance-critical applications. 

It is an extension of the C programming language and provides object-oriented features, making it a versatile choice for developers.

First, let's look at a simple C++ program that prints "Hello, World!" to the console:
```cpp
#include <iostream>
int main() {
    std::cout << "Hello, World!" << std::endl;
    return 0;
}
```

    """)
    st.markdown("""
Don't worry if you don't understand everything right away. For now, we will just focus on how to RUN the program.

First, check your OS. Only Windows, Mac and Linux are supported.

If you are using something else, you can go to the online W3Schools C++ compiler: https://www.w3schools.com/cpp/cpp_compiler.asp 

Click on the "Try it Yourself" button and you will be able to run C++ code in your browser!

If you are using Windows, Mac or Linux, you can run C++ code on your computer.

Jump to the next lesson to learn how to set up your environment and run C++ code on your machine.
    """)