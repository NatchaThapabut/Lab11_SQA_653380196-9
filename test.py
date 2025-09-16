from flask import Flask, request
from flask_restful import Resource, Api
from flasgger import Swagger

app = Flask(__name__)
api = Api(app)
swagger = Swagger(app)

movie_portal_data = [
    {
        "playlist_id": 1,
        "playlist_name": "datenight",
        "movie_list": ["The Notebook", "50 First Dates", "A Walk to Remember"]
    },
    {
        "playlist_id": 2,
        "playlist_name": "action",
        "movie_list": ["Die Hard", "Mad Max: Fury Road", "John Wick"]
    },
    {
        "playlist_id": 3,
        "playlist_name": "comedy",
        "movie_list": ["Superbad", "Step Brothers", "The Hangover"]
    }
]

class MoviePortal(Resource):
    def get(self):
        """ 
        Get a list of all movie playlists 
        ---
        responses:
          200:
            description: A list of movie playlists
        """
        return movie_portal_data, 200

    def post(self):
        """
        Create a new movie playlist
        ---
        parameters:
          - in: body
            name: MoviePlaylist
            required: true
            schema: 
                id: MoviePlaylist 
                required:
                    - playlist_name 
                    - movie_list
                properties: 
                    playlist_name: 
                        type: string 
                        description: The name of the new playlist 
                    movie_list: 
                        type: array 
                        items:
                            type: string
                        description: A list of movies in the playlist
        responses:
            201:
                description: A new movie playlist created
            400:
                description: Bad request
        """ 
        new_id = movie_portal_data[-1]['playlist_id'] + 1
        data = request.get_json()
        new_playlist = {
            'playlist_id': new_id, 
            'playlist_name': data['playlist_name'], 
            'movie_list': data['movie_list']
        }
        movie_portal_data.append(new_playlist)
        return new_playlist, 201

# Routes 
api.add_resource(MoviePortal, '/playlists')

# Run the app
if __name__ == '__main__':
    app.run(debug=True)