
# CriterionAI

CriterionAI is a content-based movie recommendation system that suggests movies similar to a given title based on textual metadata such as genres, overview, cast, crew, and keywords.  
It applies Natural Language Processing (NLP) and machine learning techniques to analyze and compare movie content.

---

## Features

- Content-based movie recommendations
- NLP-driven analysis of movie metadata
- Cosine similarity for accurate similarity scoring
- Efficient and scalable recommendation pipeline
- Interactive web interface built with Streamlit
- Dynamic movie poster display using external APIs
- Easily extendable to hybrid recommendation systems

---

## Model and Approach

CriterionAI follows a content-based filtering approach.

### Workflow

1. Movie metadata is collected and cleaned
2. Important textual features are extracted and combined
3. Text data is transformed into numerical vectors
4. Similarity between movies is computed using cosine similarity
5. Top similar movies are recommended to the user
6. Movie posters are fetched dynamically and rendered on the UI

---

## Dataset

- Source: TMDB (The Movie Database)
- The dataset contains detailed movie metadata, including:
  - Titles
  - Overviews
  - Genres
  - Keywords
  - Cast
  - Crew

To improve recommendation quality, only the most relevant cast members and the director are retained.

---

## Text Vectorization

The project uses a Bag of Words (BoW)–based text vectorization approach to convert movie metadata into numerical form.

### Purpose

- Converts unstructured text into machine-readable vectors
- Captures word frequency information
- Enables similarity comparison based on content

Stopwords are removed to reduce noise and improve semantic relevance.

---

## Similarity Metric

- Cosine similarity is used to measure similarity between movie vectors
- Similarity scores range from 0 (no similarity) to 1 (high similarity)
- Higher scores indicate stronger thematic similarity

---

## Movie Poster Display Using API Fetching

CriterionAI displays movie posters by fetching data from an external movie database API.

### How It Works

- Each movie title is mapped to a unique movie identifier
- An HTTP GET request is sent to the external API endpoint using this identifier
- The API returns structured JSON data containing poster paths and metadata
- The poster URL is constructed dynamically and rendered on the frontend

### HTTP Methods Used

- **GET**  
  Used to retrieve movie details and poster information from the external API

### Key Benefits

- Posters are loaded dynamically without storing images locally
- Ensures up-to-date visuals and metadata
- Reduces application storage overhead
- Enhances user experience through visual recommendations

---

## Libraries and Packages Used

### Python Libraries

- numpy  
- pandas  
- scikit-learn  
- nltk  
- pickle  
- requests  

### NLP and Machine Learning

- Text vectorization utilities  
- Similarity computation methods  

### Web Application

- streamlit  

---

## IDEs and Tools

- PyCharm  
- Jupyter Notebook  
- Python 3.x  
- Git and GitHub  

---

## Run Locally

### Clone the Repository

```bash
git clone https://github.com/your-username/CriterionAI.git
cd CriterionAI
