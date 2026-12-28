import streamlit as st
import hashlib

from services.pdf_service import extract_text_from_pdf
from services.chunk_service import split_text_into_chunks
from services.embedding_service import generate_embeddings
from services.vector_service import store_chunks, search_similar_chunks
from services.llm_service import generate_answer


# Page configuration
st.set_page_config(
    page_title="Document Intelligence Assistant",
    page_icon="📄",
    layout="centered"
)

st.title("📄 Document Intelligence Assistant")
st.write("Upload a PDF and ask questions about its content.")


# PDF upload
uploaded_file = st.file_uploader(
    "Upload your PDF",
    type=["pdf"]
)


if uploaded_file:

    # Generate a unique identifier based on PDF content
    pdf_bytes = uploaded_file.getvalue()
    document_id = hashlib.sha256(pdf_bytes).hexdigest()

    # Reset processing status when a different PDF is uploaded
    if st.session_state.get("document_id") != document_id:
        st.session_state["document_id"] = document_id
        st.session_state["document_ready"] = False

    # Process PDF button
    if st.button("Process PDF"):

        try:
            with st.spinner("Processing your PDF..."):

                # Step 1: Extract text
                uploaded_file.seek(0)
                extracted_text = extract_text_from_pdf(uploaded_file)

                if not extracted_text.strip():
                    st.error("No readable text found in this PDF.")
                    st.stop()

                # Step 2: Split text into chunks
                chunks = split_text_into_chunks(extracted_text)

                # Step 3: Generate embeddings
                embeddings = generate_embeddings(chunks)

                # Step 4: Store in ChromaDB
                store_chunks(
                    chunks,
                    embeddings,
                    document_id
                )

                st.session_state["document_ready"] = True

            st.success(f"PDF processed successfully! {len(chunks)} chunks stored.")

        except Exception as e:
            st.error(f"Error processing PDF: {e}")


    # Question and answer section
    if st.session_state.get("document_ready"):

        st.divider()

        st.subheader("Ask a question")

        question = st.text_input(
            "Enter your question"
        )

        if st.button("Get Answer", disabled=not question.strip()):

            try:
                with st.spinner("Finding relevant information..."):

                    # Step 5: Generate question embedding
                    query_embedding = generate_embeddings([question])[0]

                    # Step 6: Retrieve relevant chunks
                    relevant_chunks = search_similar_chunks(
                        query_embedding,
                        document_id
                    )

                    if not relevant_chunks:
                        st.warning("No relevant document content was found.")

                    else:
                        # Step 7: Prepare context
                        context = "\n\n".join(relevant_chunks)

                        # Step 8: Generate answer using Grok
                        answer = generate_answer(
                            question,
                            context
                        )

                        st.subheader("Answer")
                        st.write(answer)

                        with st.expander("View retrieved context"):
                            st.write(context)

            except Exception as e:
                st.error(f"Error generating answer: {e}")