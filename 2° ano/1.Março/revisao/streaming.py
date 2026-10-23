class Streaming:
    def __init__(self):
        self.lista_videos = []
        self.lista_musica = []
    
    def adicionar_conteudo(self):
        titulo = input("Título: ")
        tipo = int(input("Qual o tipo? 1 - Vídeo 2 - Música Digite: "))        
        if tipo == 1:
            print("Onde assistir? Netflix, HBO, YouTube, Prime")
            onde_assistir = input("Digite sua opção: ")
            lista = {
                "titulo": titulo,
                "tipo": tipo,
                "onde assistir": onde_assistir
            }

            self.lista_videos.append(lista)
            print("Vídeo adicionado!")
        elif tipo == 2:
            print("Onde ouvir? Spotify, Apple Music, YouTube")
            onde_assistir = input("Digite sua opção: ")
            lista = {
                "titulo": titulo,
                "tipo": tipo,
                "onde ouvir": onde_assistir
            }

            self.lista_musica.append(lista)
            print("Música adicionada!")
        else:
            print("Erro!")
    
    def exibir_catalogo(self):
        print("Escolha qual catálogo você quer ver")
        print("1: Vídeo")
        print("2: Música")
        op = int(input("Escolha sua opção: "))
        if op == 1:
            print(self.lista_videos)
        elif op == 2:
            print(self.lista_musica)
        else:
            print("Opção errada")
    
    def menu(self):
        while True:
            print("1: Adicionar vídeo ou música")
            print("2: Exibir catálogo")
            print("3 - Sair")
            op=int(input("Escolha uma opção: "))
            if op == 1:
                self.adicionar_conteudo()
            elif op == 2:
                self.exibir_catalogo()
            elif op == 3:
                break
            else:
                print("Opção inválida")

streaming = Streaming()
streaming.menu()

