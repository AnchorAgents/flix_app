import streamlit as st
import pandas as pd
from datetime import datetime
from actors.service import ActorsService
from genres.service import GenreService
from movies.service import MovieService
from st_aggrid import AgGrid


def show_movies():
    movies_service = MovieService()
    movies = movies_service.get_movies()

    if movies:
        st.write('Lista de Filmes:')

        movies_df = pd.json_normalize(movies)
        movies_df = movies_df.drop(columns=['actors', 'genre.id'])

        AgGrid(
            data=movies_df,
            reload_data=True,
            enableSorting=True,
            key='movies_grid',
        )
    else:
        st.warning('Nenhum filme encontrado.')

    st.title('Cadastrar novo Filme')

    title = st.text_input('Nome do Filme'),
    release_date = st.date_input(
        label='Data de lançamento',
        value=datetime.today(),
        min_value=datetime(1800, 1, 1).date(),
        max_value=datetime.today(),
        format='DD/MM/YYYY',
    )

    genre_service = GenreService()
    genres = genre_service.get_genres()
    genre_names = {genre['name']: genre['id'] for genre in genres}
    selected_genre_name = st.selectbox('Gênero', list(genre_names.keys()))

    actors_service = ActorsService()
    actors = actors_service.get_actors()
    actor_names = {actor['name']: actor['id'] for actor in actors}
    selected_actor_name = st.multiselect('Atores/Atrizes', list(actor_names.keys()))
    selected_actor_ids = [actor_names[name] for name in selected_actor_name]

    resume = st.text_area('Resumo')

    if st.button('Cadastrar'):
        new_movie = movies_service.create_movie(
            title=title,
            release_date=release_date,
            genre=genre_names[selected_genre_name],
            actors=selected_actor_ids,
            resume=resume,
        )
        if new_movie:
            st.rerun()
        else:
            st.warning('Erro ao cadastrar o filme. verifique os campos.')
