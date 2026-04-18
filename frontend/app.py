import streamlit as st
import requests

st.set_page_config(page_title="AI Resume Screener", layout="centered")

st.title("📄 AI Resume Screener")

# Inputs
file = st.file_uploader("Upload Resume", type=["pdf", "docx"])
jd = st.text_area("Job Description")

if file:
    st.success(f"Uploaded: {file.name}")

# Analyze button
if st.button("Analyze"):

    if not file or not jd.strip():
        st.warning("Please upload resume and enter job description.")
    else:
        try:
            # 🔄 Loader starts here
            with st.spinner("Analyzing resume... Please wait ⏳"):

                res = requests.post(
                    "http://localhost:8000/analyze",
                    files={"file": (file.name, file.getvalue())},
                    data={"job_description": jd},
                    timeout=60
                )

                res.raise_for_status()
                data = res.json()

            # ✅ Show results after loader completes
            st.success("Analysis Complete!")

            col1, col2 = st.columns(2)

            with col1:
                st.metric("📊 ATS Score", f"{data.get('match_percentage', 0)}%")

            st.subheader("✅ Matched Skills")
            st.write(data.get("matched_skills", []))

            st.subheader("❌ Missing Skills")
            st.write(data.get("missing_skills", []))

        except requests.exceptions.ConnectionError:
            st.error("🚫 Backend not running. Start FastAPI server.")
        
        except requests.exceptions.Timeout:
            st.error("⏳ Request timed out. Try again.")
        
        except Exception as e:
            st.error(f"Something went wrong: {str(e)}")