import streamlit as st
from PIL import Image
import pytesseract
from pdf2image import convert_from_bytes
import io

# Path to Tesseract executable (Windows only)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

st.set_page_config(page_title="OCR App", page_icon="🧠", layout="centered")
st.title("🧠 Tesseract OCR App")
st.write("Upload an image or PDF to extract text using Tesseract OCR.")

# File uploader
uploaded_file = st.file_uploader("Upload File", type=["png", "jpg", "jpeg", "pdf"])

if uploaded_file is not None:
    file_type = uploaded_file.type

    # For images
    if "image" in file_type:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image", use_column_width=True)

        if st.button("Extract Text"):
            with st.spinner("Running OCR..."):
                text = pytesseract.image_to_string(image)
            st.subheader("Extracted Text:")
            st.text_area("Text Output", text, height=250)

            st.download_button(
                label="📥 Download Text File",
                data=text,
                file_name="ocr_output.txt",
                mime="text/plain"
            )

    # For PDFs
    elif "pdf" in file_type:
        st.info("This is a PDF. Extracting text from each page...")
        if st.button("Extract Text from PDF"):
            with st.spinner("Converting PDF to images and extracting text..."):
                images = convert_from_bytes(uploaded_file.read(), dpi=300)
                all_text = ""
                for i, img in enumerate(images):
                    st.image(img, caption=f"Page {i+1}", use_column_width=True)
                    text = pytesseract.image_to_string(img)
                    all_text += f"\n--- Page {i+1} ---\n{text}\n"
            st.subheader("Extracted Text:")
            st.text_area("Text Output", all_text, height=400)
            st.download_button(
                label="📥 Download Full Text File",
                data=all_text,
                file_name="pdf_ocr_output.txt",
                mime="text/plain"
            )

else:
    st.info("Please upload an image or PDF file to start OCR.")
