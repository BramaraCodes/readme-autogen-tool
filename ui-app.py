import streamlit as st
from components.input_handler import validate_inputs
from components.readme_generator import generate_readme
from components.output_manager import save_output
from jinja2 import Template
import os

st.set_page_config(page_title="README Generator", layout="wide")

st.title("🧩 AI-Powered README Generator")
st.caption("Generate professional README files for your projects interactively.")

# --- Two-column layout ---
col1, col2 = st.columns(2)

with col1:
    st.header("📝 Input Details")

    project_name = st.text_input("Project Name")
    description = st.text_area("Short Description", height=150)
    author = st.text_input("Author Name")
    tech_stack = st.text_input("Tech Stack (comma-separated)")
    installation = st.text_area("Installation Steps", height=100)
    usage = st.text_area("Usage Instructions", height=100)
    license_type = st.selectbox("License", ["MIT", "Apache 2.0", "GPLv3", "Unlicense", "Custom"])
    
    generate_button = st.button("🚀 Generate README")

with col2:
    st.header("👀 Live Preview")

    if generate_button:
        inputs = {
            "project_name": project_name,
            "description": description,
            "author": author,
            "tech_stack": [t.strip() for t in tech_stack.split(",") if t.strip()],
            "installation": installation,
            "usage": usage,
            "license": license_type,
        }

        if validate_inputs(inputs):
            readme_content = generate_readme(inputs)
            st.markdown(readme_content)
            file_path = save_output(readme_content)

            st.download_button(
                "⬇️ Download README.md",
                open(file_path, "rb"),
                file_name="README.md"
            )
        else:
            st.error("Please fill required fields (Project Name, Description).")
