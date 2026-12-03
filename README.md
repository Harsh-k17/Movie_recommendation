# 🎬 Movie Recommendation System

A content-based Movie Recommendation System built using Python and Machine Learning. This project recommends movies based on user preferences by calculating similarity between movies.

## 🚀 Project Overview

Finding movies to watch can be difficult when there are thousands of options available. This project solves that problem by recommending movies similar to the movie selected by the user.

The recommendation engine uses a precomputed similarity matrix to identify and suggest movies with similar characteristics.

## ✨ Features

- Search and select a movie.
- Get personalized movie recommendations based on movie similarity.
- Content-based filtering approach.
- Fast recommendations using a precomputed similarity matrix.
- Simple and user-friendly interface.
- Efficient movie similarity calculations.

## 🛠️ Technologies Used

- **Python** – Core programming language.
- **Pandas** – Data manipulation and preprocessing.
- **NumPy** – Numerical operations.
- **Scikit-learn** – Machine Learning and similarity calculations.
- **Pickle** – Model serialization.
- **Streamlit** – Web application interface (if applicable).

## 📂 Project Structure

```text
movie-recommender-system/
│
├── app.py
├── movies.pkl
├── similarity.pkl
├── requirements.txt
├── .gitignore
├── .gitattributes
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Harsh-k17/Movie_recommendation.git
```

### 2. Navigate to the project directory

```bash
cd Movie_recommendation
```

### 3. Create a virtual environment (recommended)

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Download Git LFS files

Install Git LFS if it is not already installed:

```bash
git lfs install
```

Download the large model files:

```bash
git lfs pull
```

**Note:** The `similarity.pkl` file is stored using Git Large File Storage (Git LFS), not as a regular Git object.

### 6. Run the application

If the project uses Streamlit:

```bash
streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## 🧠 How It Works

1. **Data Collection:** Movie information is collected from a movie dataset.
2. **Data Preprocessing:** Movie metadata is cleaned and transformed into useful features.
3. **Feature Extraction:** Relevant movie features are converted into numerical representations.
4. **Similarity Calculation:** Similarity scores between movies are calculated using a similarity algorithm.
5. **Recommendation:** When a user selects a movie, the system identifies and displays the most similar movies.

## 📊 Recommendation Approach

This project uses Content-Based Filtering.

The system compares movie features and calculates similarity scores to identify movies that share similar characteristics.

A precomputed similarity matrix is stored in `similarity.pkl` to make recommendations faster.

## 📦 Large Model Files

The `similarity.pkl` file is approximately 176 MB.

It is managed through Git LFS to avoid GitHub's standard 100 MB file limit.

## 🔮 Future Improvements

- Add movie posters and trailers.
- Improve recommendation accuracy.
- Add user ratings and feedback.
- Develop a personalized recommendation engine.
- Deploy the application online.
- Improve the user interface and experience.

## 👨‍💻 Author

**Harsh Khandagale**

MCA Student | AI & Machine Learning Enthusiast

- GitHub: https://github.com/Harsh-k17
- LinkedIn: https://www.linkedin.com/in/harsh-khandagale
- live Demo: https://movierecommendation-zjlccgfojdh5atv3kfkhse.streamlit.app/

## ⭐ Support

If you find this project useful, consider giving it a star ⭐ on GitHub.

---

**Built with Python and Machine Learning.**
