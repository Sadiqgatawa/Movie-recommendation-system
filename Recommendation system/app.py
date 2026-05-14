import streamlit as st
import pickle


movies=pickle.load(open("data.pk1", 'rb'))
similarity=pickle.load(open("similarity.pk1", 'rb'))

movies_list=movies['title']

st.header("movie recommendation system")


select=st.selectbox("select movie from drop down", movies_list)


def recommend(movie):
    index=movies[movies['title']==movie].index[0]
    distance=sorted(list(enumerate(similarity[index])),reverse=True, key=lambda vector:vector[1])
    recommend_movies=[]
    for i in distance [0:6]:
        recommend_movies.append(movies.iloc[i[0]].title)
    return recommend_movies

if st.button("Show Recommendation"):
   movie_name=recommend(select)
   col1,col2,col3,col4,col5=st.columns(5)
   with col1:
       st.text(movie_name[1])
   with col2:
       st.text(movie_name[2])
   with col3:
       st.text(movie_name[3])
   with col4:
       st.text(movie_name[4])
   with col5:
       st.text(movie_name[5])