import pickle
import os
import streamlit as slt
import requests
import pandas as pd
import time

movies_final=pickle.load(open('movies_final.pkl','rb'))
similarity_matrix=pickle.load(open('similarity_matrix.pkl','rb'))

def fetch_poster(movie_id):
    api_key=slt.secrets['api_key']
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}&language=en-US"
    data = requests.get(url).json()
    poster_path = data['poster_path']
    return "https://image.tmdb.org/t/p/w500/" + poster_path


def recommend(movie):
    movie_index = movies_final[movies_final['title'] == movie].index[0]
    distances = similarity_matrix[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    final_recommendations=[]
    final_posters=[]
    for i in movies_list[1:6]:
        # fetch the movie poster
        movie_id =movies_final.iloc[i[0]].movie_id
        final_posters.append(fetch_poster(movie_id))
        time.sleep(0.2)
        final_recommendations.append(movies_final.iloc[i[0]].title)
    return final_recommendations,final_posters

slt.title('CriterionAI.')

option = slt.selectbox(
    'Choose the Movie you vibe with:',
    movies_final['title'].values
)

if slt.button('Find out similar movies!'):
    final_recommendations,final_posters=recommend(option)
    for i in range(5):
        slt.text(final_recommendations[i])
        slt.image(final_posters[i])

