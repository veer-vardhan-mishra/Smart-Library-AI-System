📚 Smart Library AI System
AI-Powered Book Recommendation & Analytics Platform

Made by Veer Vardhan Mishra

🚀 Project Overview

Smart Library AI System is a machine learning–powered recommendation and analytics platform designed for school libraries (Grades 6–12).

The system:

📖 Recommends books using student reading history

🧠 Builds reading personality clusters using KMeans

⚖ Applies recency-weighted personalization

📊 Provides professional analytics dashboard

🎯 Uses fallback grade-based recommendations when student data is missing

💡 Provides Explainable AI (“Because you read Science books…”)

🧠 AI Architecture
1️⃣ Content-Based Filtering

TF-IDF Vectorization on book titles

Cosine Similarity matching

Personalized student reading profile

2️⃣ Recency Weighted Model

Recent books influence recommendations more than older books.

3️⃣ Student Reading Personality Clustering

KMeans clustering

Groups students into reading behavior types

4️⃣ Intelligent Fallback System

If student data is missing:

Suggests most issued books in that grade

If grade data missing → Suggests overall most popular books

📂 Required File Structure

Create a folder:

library_app/
│
├── app.py
├── model.py
├── data/
│   ├── Library Book.xls
│   ├── Library Issue-Return History.xlsx
│   └── Library Issue-Return History (1).xlsx


⚠ Data files are NOT included due to institutional privacy policies.

📄 Required File Format

⚠ IMPORTANT:
All Excel files must have column headers starting from Row 7
(i.e., first 6 rows can contain metadata)

Use:

pd.read_excel(file, header=6)

📘 1️⃣ Library Book File

File name:

Library Book.xls


Required Columns (Starting Row 7):

Column Name	    Description
Sr. No.	        Serial number
Book Details	Book title
Library	        Library name
Status	        Available / Discard
Book Type	    BOOK / TXT
ISBN No.	    ISBN
Price	        Book price
Class No.	    Classification
Subtitle	    Subtitle
Created On	    Creation date

Minimum required:

Book Details

📙 2️⃣ Library Issue-Return History File

File name:

Library Issue-Return History.xlsx


Required Columns (Starting Row 7):

Column Name	    Description
Accession No.	Book ID
Book Title	    Title
Issued To	    Student name + ID
Class-Section	Example: IX-D
Issue Date	    Issue date
Return Date	    Return date
Status	    Return / Issued

Minimum required:

Book Title
Issued To
Class-Section
Issue Date

📗 3️⃣ Additional History File

File name:

Library Issue-Return History (1).xlsx


Same format as above.

🎓 Supported Grades

System supports:

6, 7, 8, 9, 10, 11, 12

📊 Analytics Dashboard Includes

📈 Grade-wise Issue Distribution

📚 Most Issued Books

👑 Top Readers (Grade-Section format)

📊 Student Cluster Distribution

📅 Monthly Issue Trends

🔍 Search Bar for Books

🛡 Privacy Notice

Due to institutional data protection policies:

Real student data is NOT included.

Sample template structure is provided.

Users must upload their own data files in the specified format.

⚙ Installation
pip install -r requirements.txt


Run the app:

streamlit run app.py

🧩 requirements.txt
streamlit
pandas
numpy
matplotlib
scikit-learn
openpyxl
xlrd

💼 Why This is Portfolio-Level

This project demonstrates:

Machine Learning (TF-IDF, Cosine Similarity, KMeans)

Data Cleaning & Preprocessing

Recency Weighted Personalization

Explainable AI Logic

Real-world Data Handling

Dashboard Analytics

Production-style Folder Architecture

Privacy-aware Deployment

⭐ Future Improvements

Deep Learning Embeddings

Collaborative Filtering

Online Model Retraining

Admin Dashboard

Cloud Deployment