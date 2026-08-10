import streamlit as st
import os

from dotenv import load_dotenv
from generator import generate_docs

# Load environment variables
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

# Page Configuration
st.set_page_config(
    page_title="AI Documentation Generator",
    page_icon="📄",
    layout="wide"
)

# Title
st.title("📄 AI-Powered Technical Documentation Generator")

st.write(
    "Upload a source code file or paste your code below. "
    "The AI will automatically generate professional technical documentation."
)

# File Upload
uploaded_file = st.file_uploader(
    "Upload Source Code",
    type=["py", "java", "cpp", "c", "js"]
)

code = ""

# Read uploaded file
if uploaded_file is not None:

    code = uploaded_file.read().decode("utf-8")

    st.subheader("Uploaded Code")

    st.code(code)

else:

    code = st.text_area(
        "Paste your source code here",
        height=300
    )

# Generate Documentation Button
if st.button("Generate Documentation"):

    if code.strip() == "":
        st.warning("Please upload a file or paste code.")

    elif not API_KEY:
        st.error(
            "Gemini API Key not found. Please check your .env file."
        )

    else:

        try:

            with st.spinner(
                "Generating documentation..."
            ):

                result = generate_docs(
                    code,
                    API_KEY
                )

            st.success(
                "Documentation Generated Successfully!"
            )

            st.subheader(
                "Generated Documentation"
            )

            st.markdown(result)

            # Download Button
            st.download_button(
                label="📥 Download Documentation",
                data=result,
                file_name="Generated_Documentation.md",
                mime="text/markdown"
            )

        except Exception as e:

            st.error(
                f"Error: {str(e)}"
            )

# Footer
st.markdown("---")
st.caption(
    "AI-Powered Technical Documentation Generator | Built with Streamlit & Gemini API"
)