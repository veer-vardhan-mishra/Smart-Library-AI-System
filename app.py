import streamlit as st
import matplotlib.pyplot as plt
from model import LibraryAI

st.set_page_config(page_title="Smart Library AI", layout="wide")

st.title("📚 AI-Powered Smart Library System")
st.markdown("### Portfolio-Level Machine Learning Project")

ai = LibraryAI(
        "data/Library Book.xls",
        "data/Library Issue-Return History.xlsx",
        "data/Library Issue-Return History (1).xlsx"
)

# ----------------------------
# SIDEBAR SEARCH
# ----------------------------
st.sidebar.header("🔎 Student Search")

student_name = st.sidebar.text_input("Enter Student Name")
grade = st.sidebar.text_input("Enter Grade (e.g., IX)")

if st.sidebar.button("Generate Recommendation"):

    result, explanation = ai.recommend_for_student(
        student_name,
        grade
    )

    st.subheader("📖 Recommended Books")
    st.info(explanation)
    st.dataframe(result, use_container_width=True)

# ----------------------------
# ANALYTICS SECTION
# ----------------------------
st.divider()
st.header("📊 Advanced Library Analytics")

col1, col2 = st.columns(2)

with col1:
    st.subheader("🔥 Most Issued Books")
    top_books = ai.get_top_books()
    st.dataframe(top_books)

    plt.figure()
    plt.bar(top_books["Book"], top_books["Times Issued"])
    plt.xticks(rotation=90)
    st.pyplot(plt)

with col2:
    st.subheader("🏆 Top Readers")
    top_readers = ai.get_top_readers()
    st.dataframe(top_readers)

    plt.figure()
    plt.bar(top_readers["Student"], top_readers["Books Issued"])
    plt.xticks(rotation=90)
    st.pyplot(plt)

st.divider()

st.subheader("📘 Grade-wise Reading Distribution")
grade_data = ai.grade_analysis()
st.dataframe(grade_data)

plt.figure()
plt.bar(grade_data["Grade"], grade_data["Total Issues"])
plt.xticks(rotation=90)
st.pyplot(plt)

st.divider()

st.subheader("📅 Monthly Issue Trend")
monthly = ai.monthly_trend()

if not monthly.empty:
    st.dataframe(monthly)

    plt.figure()
    plt.plot(monthly["Month"], monthly["Issues"])
    st.pyplot(plt)

st.markdown("---")
st.markdown("Made by **Veer Vardhan Mishra** 🚀")