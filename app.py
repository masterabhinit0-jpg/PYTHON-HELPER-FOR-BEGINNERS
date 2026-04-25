import streamlit as st

st.title("CODE HELPER FOR BEGINNERS")

st.header("Welcome to Code Helper!")

st.write("This is a simple app to help beginners with coding.")

# Add some basic functionality
name = st.text_input("Enter your name:")
if name:
    st.write(f"Hello, {name}! Welcome to coding.")

st.subheader("Basic Tips:")
st.write("- Start with simple projects")
st.write("- Practice regularly")
st.write("- Don't be afraid to make mistakes")

st.subheader("Useful Resources:")
st.write("- [Python Documentation](https://docs.python.org)")
st.write("- [Streamlit Docs](https://docs.streamlit.io)")
st.write("- [GitHub](https://github.com)")

st.header("Coding Practice Area")

st.write("Write your Python code here to practice:")

code_input = st.text_area("Enter your code:", height=200, placeholder="print('Hello, World!')")

if st.button("Show Code"):
    if code_input.strip():
        st.code(code_input, language='python')
        st.success("Code displayed above!")
    else:
        st.warning("Please enter some code first.")