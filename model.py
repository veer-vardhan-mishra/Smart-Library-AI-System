import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.cluster import KMeans


class LibraryAI:

    def __init__(self, book_path, history1_path, history2_path):

        self.books = pd.read_excel(book_path, header=6)
        h1 = pd.read_excel(history1_path, header=6)
        h2 = pd.read_excel(history2_path, header=6)

        self.history = pd.concat([h1, h2], ignore_index=True)

        self.clean_data()
        self.build_models()

    # ----------------------------
    # CLEAN DATA
    # ----------------------------
    def clean_data(self):

        self.books.columns = self.books.columns.str.strip()
        self.history.columns = self.history.columns.str.strip()

        self.books["Book Details"] = self.books["Book Details"].astype(str)

        self.history["Book Title"] = self.history["Book Title"].astype(str)
        self.history["Issued To"] = self.history["Issued To"].astype(str)
        self.history["Class-Section"] = self.history["Class-Section"].astype(str)

        self.history["Issued To"] = self.history["Issued To"].str.upper()

        # Extract Grade safely
        self.history["Grade"] = (
            self.history["Class-Section"]
            .str.extract(r'([IVX]+|\d+)')[0]
        )

        # Convert Issue Date
        if "Issue Date" in self.history.columns:
            self.history["Issue Date"] = pd.to_datetime(
                self.history["Issue Date"], errors="coerce"
            )

    # ----------------------------
    # BUILD MODELS
    # ----------------------------
    def build_models(self):

        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.book_vectors = self.vectorizer.fit_transform(
            self.books["Book Details"]
        )

        # Student Personality Clustering
        student_counts = (
            self.history.groupby("Issued To")
            .size()
            .reset_index(name="Count")
        )

        if len(student_counts) >= 3:
            self.kmeans = KMeans(n_clusters=3, random_state=42)
            student_counts["Cluster"] = self.kmeans.fit_predict(
                student_counts[["Count"]]
            )
            self.student_clusters = student_counts
        else:
            self.student_clusters = None

    # ----------------------------
    # PERSONALIZED RECOMMENDATION
    # ----------------------------
    def recommend_for_student(self, student_name, grade):

        student_name = student_name.upper()

        student_data = self.history[
            self.history["Issued To"].str.contains(student_name, na=False)
        ].copy()

        # =========================
        # 1️⃣ PERSONALIZED MODEL
        # =========================
        if len(student_data) > 0:

            # Weight recent books more
            if "Issue Date" in student_data.columns:
                student_data = student_data.sort_values(
                    "Issue Date", ascending=False
                )
                student_data["Weight"] = np.linspace(
                    1.5, 1.0, len(student_data)
                )
            else:
                student_data["Weight"] = 1

            read_books = student_data["Book Title"].unique()
            read_vectors = self.vectorizer.transform(read_books)

            student_profile = np.asarray(
                np.average(
                    read_vectors.toarray(),
                    axis=0,
                    weights=student_data["Weight"][:len(read_books)]
                )
            ).reshape(1, -1)

            similarity = cosine_similarity(
                student_profile,
                self.book_vectors
            ).flatten()

            recommended_idx = np.argsort(similarity)[::-1]

            recommendations = []

            for idx in recommended_idx:
                book = self.books.iloc[idx]["Book Details"]

                if book not in read_books:
                    recommendations.append(
                        (
                            book,
                            round(similarity[idx], 3)
                        )
                    )

                if len(recommendations) == 5:
                    break

            explanation = (
                f"Because you previously read: "
                f"{', '.join(read_books[:3])}"
            )

            return pd.DataFrame(
                recommendations,
                columns=["Recommended Book", "Match Score"]
            ), explanation

        # =========================
        # 2️⃣ GRADE FALLBACK
        # =========================
        grade_data = self.history[
            self.history["Grade"] == grade
        ]

        if len(grade_data) > 0:

            top_books = (
                grade_data["Book Title"]
                .value_counts()
                .head(5)
                .reset_index()
            )

            top_books.columns = [
                "Recommended Book",
                "Times Issued"
            ]

            explanation = (
                "Based on most popular books in your grade."
            )

            return top_books, explanation

        # =========================
        # 3️⃣ GLOBAL FALLBACK
        # =========================
        fallback = (
            self.history["Book Title"]
            .value_counts()
            .head(5)
            .reset_index()
        )

        fallback.columns = [
            "Recommended Book",
            "Times Issued"
        ]

        explanation = "Based on overall trending books."

        return fallback, explanation

    # ----------------------------
    # ANALYTICS
    # ----------------------------
    def get_top_books(self):
        df = (
            self.history["Book Title"]
            .value_counts()
            .head(10)
            .reset_index()
        )
        df.columns = ["Book", "Times Issued"]
        return df

    def get_top_readers(self):
        df = (
            self.history["Issued To"]
            .value_counts()
            .head(10)
            .reset_index()
        )
        df.columns = ["Student", "Books Issued"]
        return df

    def grade_analysis(self):
        df = (
            self.history["Grade"]
            .value_counts()
            .reset_index()
        )
        df.columns = ["Grade", "Total Issues"]
        return df

    def monthly_trend(self):
        if "Issue Date" in self.history.columns:
            df = (
                self.history
                .groupby(self.history["Issue Date"].dt.month)
                .size()
                .reset_index(name="Issues")
            )
            df.columns = ["Month", "Issues"]
            return df
        return pd.DataFrame()
