import streamlit as st
from PIL import Image
from ai_service import debug_code, find_issue

# Sidebar
with st.sidebar:
    st.header("**Controls**")

    img = st.file_uploader("Upload code screenshot to debug it")
    if img:
        # pil_image = Image.open(img)
        st.subheader("Uploaded screenshot")
        st.image(img)
    
    solve_type = st.selectbox("How you want to solve this problem?", ("Hints", "Solution"), index=None)

    pressed = st.button("Debug", type="primary")


# Content
st.header("**AI Code Debugger < / >**")
st.divider()

if pressed and not img:
    st.error("Upload screenshot to debug!")
if pressed and img and not solve_type:
    st.error("Please select solve type to debug your code!")

if pressed and img and solve_type:
    pil_image = Image.open(img)
    with st.container(border=True):
        st.header("The Issue")
        with st.spinner(f"AI is working to find the issue...."):
            res = find_issue(pil_image)
            st.markdown(res)

    with st.container(border=True):
        st.header(solve_type)
        with st.spinner(f"AI is working to give you {solve_type}"):
            res = debug_code(pil_image, solve_type)

            st.markdown(res)
     

