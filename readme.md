# Nitranslate
## 1. Introduction
Nitranslate is a program whose main purpose is to let you translate texts in a simple and fast way.

## 2. How to use it
* When you run the application, the focus will land on the combo box used to select the source language. You can select it with the up and down arrow keys.
* Next, you will find an edit box, where you will enter the text you want to translate.
* The next control is a button which, as its name suggests, is used to perform the translation and copy it to the clipboard.
### Note for Linux users
If you use Linux, you need the xclip package to copy the text to the clipboard.

## Packaging the program as an executable
In this section we explain how to package this program as an executable binary (Linux) or a .zip file (Windows):
### Windows
* First, the Python version we use for our workflow is 3.13
* We create a virtual environment (python3 -m venv env) and activate it
* We install the following packages: deep-translator, wxPython, pyperclip and pyinstaller
* Then, from the root of the repository, we run pyinstaller nitranslate.pyw, and you will get a folder containing the program and all its dependencies

### Linux
On Linux the process is very similar. Keep in mind that the Python version shipped by your distribution must be compatible with pyinstaller, deep-translator and wxPython.  
Since there is a wide variety of distributions, I chose to explain how to package the program on [Debian](https://debian.org).  
* First, we update all packages: sudo apt update && sudo apt upgrade -y
* We install wxPython from the apt repositories (since installing it with pip gives an error) with the following command: sudo apt install python3-wxgtk4.0
* Then, we create a virtual environment with the system packages included: python3 -m venv env --system-site-packages
* We enter it with the following command: source env/bin/activate
* We install the packages from pip: pip install pyinstaller pyperclip deep-translator
* Finally, we create the executable file, which in this case will be a single file for easy integration, for example, with Debian .deb packages: pyinstaller --onefile nitranslate.pyw
