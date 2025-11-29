import streamlit as st
import summarization_lib as glib
import file_processor

st.set_page_config(page_title="Document Summarization")
st.title("Document Summarization")

# File uploader widget for PDF and TXT files
uploaded_file = st.file_uploader("Upload a document (PDF or TXT)", type=["pdf", "txt"])

# Display uploaded filename if a file is uploaded
if uploaded_file is not None:
    st.info(f"Uploaded file: {uploaded_file.name}")

input_text = st.text_area("How would you like the document summarized?")

summarize_button = st.button("Summarize")

if summarize_button:
    # Validate that a file has been uploaded
    if uploaded_file is None:
        st.error("Please upload a document file (PDF or TXT) before summarizing.")
    elif not input_text.strip():
        st.error("Please provide a prompt for summarization.")
    else:
        st.subheader("Summary")
        
        with st.spinner("Running..."):
            try:
                # Get file content and format
                doc_content = uploaded_file.read()
                doc_format = file_processor.get_file_format(uploaded_file.name)
                
                # Generate summary
                response_content = glib.get_summary(
                    doc_content=doc_content,
                    doc_format=doc_format,
                    prompt=input_text,
                    doc_name=uploaded_file.name
                )
                st.write(response_content)
                
            except ValueError as e:
                st.error(f"Invalid file format: {str(e)}")
            except Exception as e:
                st.error(f"An error occurred: {str(e)}")

