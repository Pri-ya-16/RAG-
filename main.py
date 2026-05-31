import streamlit as st
import requests


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(

    page_title="AI PDF Chatbot",

    page_icon="🤖",

    layout="wide"
)


# =====================================================
# TITLE
# =====================================================

st.title("🤖 AI PDF Chatbot")

st.write("Upload PDF and ask questions from documents")


# =====================================================
# BACKEND URL
# =====================================================

BASE_URL = "http://127.0.0.1:8000"


# =====================================================
# SIDEBAR - PDF UPLOAD
# =====================================================

st.sidebar.header("📄 Upload PDF")


user_id = st.sidebar.text_input(

    "Enter User ID",

    value="user123"
)


uploaded_file = st.sidebar.file_uploader(

    "Choose PDF File",

    type=["pdf"]
)


# =====================================================
# UPLOAD BUTTON
# =====================================================

if st.sidebar.button("Upload PDF"):

    if uploaded_file is not None:

        try:

            with st.spinner("Uploading PDF..."):

                files = {

                    "file": (

                        uploaded_file.name,

                        uploaded_file,

                        "application/pdf"
                    )
                }

                data = {

                    "user_id": user_id
                }

                response = requests.post(

                    f"{BASE_URL}/upload",

                    files=files,

                    data=data
                )

                st.write("Upload Status:", response.status_code)

                st.write("Upload Response:", response.text)

                if response.status_code == 200:

                    result = response.json()

                    st.sidebar.success(

                        f"""
                        ✅ PDF Uploaded Successfully

                        Chunks Created:
                        {result['chunks_created']}
                        """
                    )

                else:

                    st.sidebar.error("❌ Upload Failed")

        except Exception as e:

            st.sidebar.error(str(e))

    else:

        st.sidebar.warning("Please upload a PDF file")


# =====================================================
# ASK QUESTION SECTION
# =====================================================

st.header("💬 Ask Questions")


question = st.text_input(

    "Enter your question"
)


# =====================================================
# ASK AI BUTTON
# =====================================================

if st.button("Ask AI"):

    if question.strip() != "":

        try:

            with st.spinner("Generating Answer..."):

                payload = {

                    "user_id": str(user_id),

                    "question": str(question)
                }

                st.write("Sending Payload:")

                st.json(payload)

                response = requests.post(

                    f"{BASE_URL}/ask",

                    json=payload
                )

                st.write("Status Code:", response.status_code)

                st.write("Raw Response:")

                st.text(response.text)

                if response.status_code == 200:

                    result = response.json()

                    st.subheader("📌 Question")

                    st.write(result["question"])

                    st.subheader("🤖 Answer")

                    st.success(result["answer"])

                else:

                    st.error("❌ Backend Error")

        except Exception as e:

            st.error(f"❌ Connection Error\n\n{str(e)}")

    else:

        st.warning("Please enter a question")