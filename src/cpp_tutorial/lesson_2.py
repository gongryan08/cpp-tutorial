import streamlit as st

def run():
    st.title("Lesson 2: Compiler Setup")
    st.markdown("""
In this lesson, we will set up the environment to compile and run C++ code on your machine.

First, check your operating system:

Then, follow the instructions for your OS to set up the C++ compiler and run C++ code.

Windows: 

1. Download and install the compiler from [MinGW](https://sourceforge.net/projects/mingw/).

2. During installation, make sure to select the "mingw32-gcc-g++" package to install the C++ compiler.

3. After installation, add the path to the `bin` directory of MinGW to your system's PATH environment variable. This allows you to run the compiler from any command prompt.

4. Open a command prompt and type `g++ --version` to verify that the compiler is installed correctly.

5. Now, you will download my compiler GUI which is here: TODO: Add link to my compiler GUI

Password: B3aZhnWw

6. You are ready!

Mac:

1. Install Xcode from the App Store. This will include the Clang compiler.

2. Open a terminal and type `clang++ --version` to verify that the compiler is installed correctly.

3. Now, you will download my compiler GUI which is here: TODO: Add link to my compiler GUI
4. You are ready!

Linux:
1. Open a terminal and install the build-essential package by running the following command:
```bash
sudo apt-get update
sudo apt-get install build-essential
```
2. After installation, type `g++ --version` to verify that the compiler is installed correctly.

3. Now, you will download my compiler GUI which is here: TODO: Add link to my compiler GUI

4. You are ready!
    """)