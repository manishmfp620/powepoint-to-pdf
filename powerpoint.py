import streamlit as st
import os
import subprocess
import shutil

# Page config
st.set_page_config(page_title="PPTX to PDF Converter", page_icon="📄")

st.title("📄 PowerPoint to PDF Converter")
st.write("Upload your PowerPoint file (.pptx) and convert it to PDF instantly.")

def convert_to_pdf(input_path, output_folder):
    # LibreOffice command to convert files
    # Note: This relies on LibreOffice being installed in the environment (packages.txt)
    cmd = [
        "libreoffice", 
        "--headless", 
        "--convert-to", 
        "pdf", 
        "--outdir", 
        output_folder, 
        input_path
    ]
    
    try:
        process = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        return process.returncode == 0
    except Exception as e:
        st.error(f"Error occurred: {e}")
        return False

# File Uploader
uploaded_file = st.file_uploader("Choose a PPTX file", type=["pptx", "ppt"])

if uploaded_file is not None:
    # Save uploaded file temporarily
    with open(f"temp_{uploaded_file.name}", "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    st.success(f"File '{uploaded_file.name}' uploaded successfully!")
    
    if st.button("Convert to PDF"):
        with st.spinner("Converting... This might take a few seconds."):
            # Create output directory
            output_dir = "converted_files"
            os.makedirs(output_dir, exist_ok=True)
            
            input_file_path = f"temp_{uploaded_file.name}"
            
            # Run Conversion
            success = convert_to_pdf(input_file_path, output_dir)
            
            if success:
                # Get the name of the converted file
                pdf_filename = os.path.splitext(uploaded_file.name)[0] + ".pdf"
                pdf_path = os.path.join(output_dir, pdf_filename)
                
                if os.path.exists(pdf_path):
                    st.balloons()
                    st.success("Conversion Successful!")
                    
                    # Read the PDF file for download
                    with open(pdf_path, "rb") as pdf_file:
                        PDFbyte = pdf_file.read()

                    st.download_button(
                        label="⬇️ Download PDF",
                        data=PDFbyte,
                        file_name=pdf_filename,
                        mime='application/octet-stream'
                    )
                else:
                    st.error("Conversion failed. PDF file not found.")
            else:
                st.error("Conversion failed. Please try again.")
            
            # Cleanup
            if os.path.exists(input_file_path):
                os.remove(input_file_path)
            # We keep the output folder for now or you can clean it up using shutil
