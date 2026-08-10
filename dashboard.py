from vector_store import store_embeddings, search_documents
from embedding_generator import generate_embeddings
from text_chunker import chunk_text
from text_cleaner import clean_text
from document_processor import extract_text
from video_detector import detect_video
from detector import detect_ppe

import cv2
import streamlit as st
import os


def dashboard_page():

    # ---------- Sidebar ----------
    with st.sidebar:

        st.title("VisionDeskAI")

        st.markdown("---")

        st.write("👤 **Welcome**")
        st.write(st.session_state.user)

        st.markdown("---")

        menu = st.radio(
            "Navigation",
            [
                "🏠 Dashboard",
                "📤 Upload Image",
                "🎥 Upload Video",
                "📄 Document Processing"
            ]
        )

        st.markdown("---")

        if st.button("🚪 Logout", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.user = ""
            st.rerun()

    # ---------- Main Page ----------

    st.title("🛡️ Intelligent Visual Analytics Platform")

    # ==========================================================
    # Dashboard
    # ==========================================================

    if menu == "🏠 Dashboard":

        st.subheader("Dashboard")
        st.info("Welcome to VisionDeskAI")

    # ==========================================================
    # Image Detection
    # ==========================================================

    elif menu == "📤 Upload Image":

        st.subheader("Upload Image")

        uploaded_file = st.file_uploader(
            "Choose an image",
            type=["jpg", "jpeg", "png"]
        )

        if uploaded_file is not None:

            st.image(
                uploaded_file,
                caption="Uploaded Image",
                use_container_width=True
            )

            if st.button("🔍 Analyze"):

                os.makedirs("uploads", exist_ok=True)

                image_path = os.path.join(
                    "uploads",
                    uploaded_file.name
                )

                image_bytes = uploaded_file.getvalue()

                with open(image_path, "wb") as f:
                    f.write(image_bytes)

                st.success("Image saved successfully!")

                result_image, detected_objects = detect_ppe(image_path)

                result_image = cv2.cvtColor(
                    result_image,
                    cv2.COLOR_BGR2RGB
                )

                st.image(
                    result_image,
                    caption="Detection Result",
                    use_container_width=True
                )

                st.subheader("Detected Objects")

                if detected_objects:
                    for obj in detected_objects:
                        st.write(f"✅ {obj}")
                else:
                    st.warning("No PPE objects detected.")

    # ==========================================================
    # Video Detection
    # ==========================================================

    elif menu == "🎥 Upload Video":

        st.subheader("Upload Video")

        uploaded_video = st.file_uploader(
            "Choose a video",
            type=["mp4", "avi", "mov"]
        )

        if uploaded_video is not None:

            st.video(uploaded_video)

            if st.button("🔍 Analyze Video"):

                os.makedirs("uploads", exist_ok=True)

                video_path = os.path.join(
                    "uploads",
                    uploaded_video.name
                )

                with open(video_path, "wb") as f:
                    f.write(uploaded_video.getbuffer())

                output_video_path = os.path.join(
                    "uploads",
                    f"annotated_{uploaded_video.name}"
                )

                detect_video(video_path, output_video_path)

                st.success("Video analysis completed!")

                with open(output_video_path, "rb") as video_file:
                    video_bytes = video_file.read()

                st.video(video_bytes)

    # ==========================================================
    # Document Processing
    # ==========================================================

    elif menu == "📄 Document Processing":

        st.subheader("📄 Document Processing & Knowledge Extraction")

        uploaded_doc = st.file_uploader(
            "Upload PDF or DOCX",
            type=["pdf", "docx"]
        )

        if uploaded_doc is not None:

            st.success("Document uploaded successfully!")

            os.makedirs("documents", exist_ok=True)

            file_path = os.path.join(
                "documents",
                uploaded_doc.name
            )

            with open(file_path, "wb") as f:
                f.write(uploaded_doc.getbuffer())

            if st.button("📖 Extract Text"):

                extracted_text = extract_text(file_path)

                cleaned_text = clean_text(extracted_text)

                chunks = chunk_text(cleaned_text)

                embeddings = generate_embeddings(chunks)
                store_embeddings(chunks, embeddings)
                st.session_state["document_processed"] = True

                st.subheader("Cleaned Document")

                st.text_area(
                    "Document Content",
                    cleaned_text,
                    height=300
                )

                st.subheader("Text Chunks")

                for i, chunk in enumerate(chunks, start=1):

                    with st.expander(f"Chunk {i}"):

                        st.write(chunk)

                st.subheader("Embedding Information")

                st.write("Number of Chunks:", len(chunks))
                st.write("Number of Embeddings:", len(embeddings))
                st.write("Embedding Dimension:", len(embeddings[0]))
                st.success("Embeddings stored successfully in ChromaDB!")
            if st.session_state.get("document_processed", False):

                st.markdown("---")

                st.subheader("💬 Ask Questions About Your Document")

                question = st.text_input("Enter your question")

                if st.button("🔍 Search Document"):

                    if question.strip():

                        results = search_documents(question)

                        documents = results["documents"][0]

                        st.subheader("Best Match")
                        st.write(documents[0])

                        if len(documents) > 1:
                            st.subheader("Other Relevant Results")

                            for i, doc in enumerate(documents[1:], start=2):
                                with st.expander(f"Result {i}"):
                                    st.write(doc)