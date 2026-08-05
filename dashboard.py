from video_detector import detect_video
from detector import detect_ppe
import tempfile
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
                "🎥 Upload Video"
            ]
        )

        st.markdown("---")

        if st.button("🚪 Logout", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.user = ""
            st.rerun()

    # ---------- Main Page ----------

    st.title("🛡️ Intelligent Visual Analytics Platform")

    if menu == "🏠 Dashboard":

        st.subheader("Dashboard")
        st.info("Welcome to VisionDeskAI")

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

                import os

    # Create uploads folder if it doesn't exist
                os.makedirs("uploads", exist_ok=True)

    # Save image with original filename
                image_path = os.path.join("uploads", uploaded_file.name)

                image_bytes = uploaded_file.getvalue()

                st.write("Image size:", len(image_bytes))

                with open(image_path, "wb") as f:
                    f.write(image_bytes)

                st.success("Image saved successfully!")

                st.write("Saved Image:", image_path)
                st.write("File Exists:", os.path.exists(image_path))

    # Run detection
                result_image, detected_objects = detect_ppe(image_path)

    # Convert BGR -> RGB
                result_image = cv2.cvtColor(result_image, cv2.COLOR_BGR2RGB)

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

    elif menu == "🎥 Upload Video":
        
        st.subheader("Upload Video")

        uploaded_video = st.file_uploader(
            "Choose a video",
            type=["mp4", "avi", "mov"]
        )

        if uploaded_video is not None:

            st.video(uploaded_video)

            if st.button("🔍 Analyze Video"):

                # Create uploads folder if it doesn't exist
                os.makedirs("uploads", exist_ok=True)

                # Save video with original filename
                video_path = os.path.join("uploads", uploaded_video.name)

                video_bytes = uploaded_video.getvalue()

                st.write("Video size:", len(video_bytes))

                with open(video_path, "wb") as f:
                    f.write(video_bytes)

                st.success("Video saved successfully!")

                st.write("Saved Video:", video_path)
                st.write("File Exists:", os.path.exists(video_path))

                # Define output path for annotated video
                output_video_path = os.path.join(
                    "uploads", f"annotated_{uploaded_video.name}"
                )

                # Run detection on the video
                detect_video(video_path, output_video_path)

                st.success("Video analysis completed!")

                # Display the annotated video
                st.video(output_video_path)