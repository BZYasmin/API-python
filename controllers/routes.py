from flask import render_template, request
import urllib.request
import json

def init_app(app):
    @app.route('/')
    def home():
        return render_template('index.html')
    
    @app.route('/musicas')
    def musicas():
      
        try:
            url = 'https://api.deezer.com/chart/0/tracks'
            response = urllib.request.urlopen(url)
            api_data = response.read()
            music_data = json.loads(api_data)
            musicas = music_data.get('data', [])
        except Exception as e:
            print(f"Erro ao buscar músicas: {e}")
            musicas = []
        
        return render_template('musicas.html', musicas=musicas)
    
    @app.route('/buscar', methods=['GET', 'POST'])
    def buscar_musicas():
        query = ''
        musicas = []
        
        if request.method == 'POST':
            query = request.form.get('query', '')
        else:
            query = request.args.get('q', '')
        
        if query:
            try:
              
                query_encoded = urllib.parse.quote(query)
                url = f'https://api.deezer.com/search?q={query_encoded}'
                response = urllib.request.urlopen(url)
                api_data = response.read()
                music_data = json.loads(api_data)
                musicas = music_data.get('data', [])
            except Exception as e:
                print(f"Erro na busca: {e}")
        
        return render_template('buscar.html', musicas=musicas, query=query)
    
    @app.route('/musica/<int:id>')
    def musica_detalhes(id):
        try:
           
            url = f'https://api.deezer.com/track/{id}'
            response = urllib.request.urlopen(url)
            api_data = response.read()
            musica = json.loads(api_data)
            
        except Exception as e:
            print(f"Erro ao buscar música: {e}")
            musica = None
        
        return render_template('musica_detalhes.html', musica=musica)
    
    @app.route('/artista/<int:id>')
    def artista_detalhes(id):
        try:
           
            url = f'https://api.deezer.com/artist/{id}'
            response = urllib.request.urlopen(url)
            api_data = response.read()
            artista = json.loads(api_data)
            
        except Exception as e:
            print(f"Erro ao buscar artista: {e}")
            artista = None
        
        return render_template('artista_detalhes.html', artista=artista)
    
    @app.route('/album/<int:id>')
    def album_detalhes(id):
        try:
           
            url = f'https://api.deezer.com/album/{id}'
            response = urllib.request.urlopen(url)
            api_data = response.read()
            album = json.loads(api_data)
            
        except Exception as e:
            print(f"Erro ao buscar álbum: {e}")
            album = None
        
        return render_template('album_detalhes.html', album=album)
    
    @app.route('/generos')
    def generos():
        try:
           
            url = 'https://api.deezer.com/genre'
            response = urllib.request.urlopen(url)
            api_data = response.read()
            generos_data = json.loads(api_data)
            generos = generos_data.get('data', [])
        except Exception as e:
            print(f"Erro ao buscar gêneros: {e}")
            generos = []
        
        return render_template('generos.html', generos=generos)
    
    @app.route('/genero/<int:id>')
    def genero_detalhes(id):
        try:
           
            url = f'https://api.deezer.com/genre/{id}'
            response = urllib.request.urlopen(url)
            api_data = response.read()
            genero = json.loads(api_data)
            
        except Exception as e:
            print(f"Erro ao buscar gênero: {e}")
            genero = None
        
        return render_template('genero_detalhes.html', genero=genero)