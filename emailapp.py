import streamlit as st
from ml_backend import ml_backend  # Import the backend logic

# Title and author display
st.title("Automated Email Generator App")

coder = '<h1 style="font-family:Times-New-Roman; color:Red; font-size: 20px;">by Group - 2</h1>'
st.markdown(coder, unsafe_allow_html=True)

st.title("Generate Email")

backend = ml_backend()  # Initialize the backend

# Streamlit form for input
with st.form(key="form"):
    prompt = st.text_input("Describe the Kind of Email you want to be written:")
    st.text("(Example: Write me a professional sounding email to my boss)")
    

    start = st.text_input("Begin writing the first few or several words of your email:")

    slider = st.slider("How many characters do you want your email to be? ", min_value=64, max_value=750)
    st.text("(A typical email is usually 100-500 characters)")

    submit_button = st.form_submit_button(label='Generate Email')

    if submit_button:
        with st.spinner("Generating Email..."):
            output = backend.generate_email(prompt, start, slider)  # Call to backend to generate email
        st.markdown("# Email Output:")
        st.subheader(output)

        st.markdown("__")

        st.subheader("You can press the Generate Email Button again if you're unhappy with the model's output")

        st.markdown("__")

        st.markdown("# Send Your Email Now")

        # Construct email link for sending the email directly via Gmail
        url = "https://mail.google.com/mail/?view=cm&fs=1&to=&su=&body=" + backend.replace_spaces_with_pluses(start + output)

        st.markdown(f"[Click me to send the email]({url})")