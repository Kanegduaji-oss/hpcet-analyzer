import streamlit as st
import pandas as pd
from PyPDF2 import PdfReader

# --- PAGE CONFIG ---
st.set_page_config(page_title="HPCET 2026 Analysis Hub", layout="wide")

# --- DATABASE SIMULATION ---
# In a real app, you'd populate this from your PDF analysis
subjects = ["Physics", "Chemistry", "Biology"]

def get_hpcet_mock_data(subject):
    # This represents your list of 200 questions
    return pd.DataFrame({
        "Question": [f"{subject} Question Sample {i+1}: What is the principle of...?" for i in range(200)],
        "Topic": ["Mechanics", "Thermodynamics", "Optics", "Organic", "Genetics"] * 40,
        "Difficulty": ["Medium", "High", "Low"] * 66 + ["Medium", "High"]
    })

# --- SIDEBAR ---
st.sidebar.title("HPCET Prep Navigator")
app_mode = st.sidebar.selectbox("Choose a Section", ["Home", "PYQ Analyzer", "Question Bank"])

# --- MODE: HOME ---
if app_mode == "Home":
    st.title("🎓 HPCET 2026 Preparation Portal")
    st.markdown("""
    Welcome! This tool helps you focus on the **150-question pattern** (Section A & B).
    * **Physics:** 60 Questions (Attempt 50)
    * **Chemistry:** 60 Questions (Attempt 50)
    * **Biology/Math:** 60 Questions (Attempt 50)
    * **Marking:** +4 for Correct | -1 for Incorrect
    """)
    st.info("Upload your PYQs in the 'PYQ Analyzer' tab to extract new questions.")

# --- MODE: PYQ ANALYZER (PDF SCRAPER) ---
elif app_mode == "PYQ Analyzer":
    st.title("📄 PDF PYQ Scraper")
    uploaded_file = st.file_uploader("Upload HPCET PDF", type="pdf")
    
    if uploaded_file:
        reader = PdfReader(uploaded_file)
        raw_text = ""
        for page in reader.pages:
            raw_text += page.extract_text()
        
        st.success("Text Extracted Successfully!")
        if st.button("Analyze Key Topics"):
            # Simple keyword frequency analysis
            keywords = ["Force", "Bond", "Cell", "Acid", "Velocity"]
            found = {k: raw_text.count(k) for k in keywords}
            st.write("Top Recurring Keywords in this paper:", found)

# --- MODE: QUESTION BANK (THE 200 LIST) ---
elif app_mode == "Question Bank":
    st.title("📚 Subject-Wise Question Bank (600 Total)")
    selected_sub = st.selectbox("Select Subject", subjects)
    
    data = get_hpcet_mock_data(selected_sub)
    
    # Filter by topic
    topic_list = data["Topic"].unique()
    selected_topic = st.multiselect("Filter by Topic", topic_list, default=topic_list)
    
    filtered_data = data[data["Topic"].isin(selected_topic)]
    
    st.write(f"Showing {len(filtered_data)} questions for {selected_sub}")
    st.table(filtered_data.head(20)) # Show first 20 for preview
    
    if st.button("Generate Random 30-Question Mock Test"):
        mock_test = filtered_data.sample(30)
        st.write("### Your Section B Practice Set")
        for i, row in mock_test.iterrows():
            st.write(f"**Q{i+1}:** {row['Question']} *(Topic: {row['Topic']})*")