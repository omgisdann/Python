import tkinter as tk
import webbrowser

class Programa:
    def __init__(self):
        self.janela = tk.Tk()
        self.janela.title("LETSTUDYT")
        self.janela.geometry("1000x225")

    def cabecalho(self):
        self.frame_cabecalho = tk.Frame(self.janela)
        self.frame_cabecalho.place(x=0, y=0, width=1000, height=100)
        canvas = tk.Canvas(self.frame_cabecalho,width=1000, height=100, bg="powder blue")
        canvas.pack()
        canvas.create_text(500, 50, text="LET STUDY TOGETHER", font=("Arial", 40))

        
    def corpo(self):
        self.frame_corpo = tk.Frame(self.janela, bg="white")
        self.frame_corpo.place(x=0, y=100, width=1000, height=600)

        self.botao_python = tk.Button(self.frame_corpo, text= 'Aprender Python', command=self.funcionalidade_py)
        self.botao_python.place(x=0, y=5)

        self.botao_java = tk.Button(self.frame_corpo, text='Aprender Java', command=self.funcionalidade_java)
        self.botao_java.place(x=0, y=35)

        self.botao_js = tk.Button(self.frame_corpo, text='Aprender JavaScript', command=self.funcionalidade_js)
        self.botao_js.place(x=0, y=65)

        self.botao_C = tk.Button(self.frame_corpo, text='Aprender C', command=self.funcionalidade_C)
        self.botao_C.place(x=0, y=95)

        self.botao_assembly = tk.Button(self.frame_corpo, text='Aprender Assembly', command=self.funcionalidade_assembly)
        self.botao_assembly.place(x=200, y=5)

        
    def funcionalidade_py(self):
        nova = tk.Toplevel(self.janela)
        nova.title("Aprenda Python")
        nova.geometry("600x200")
        primeiro = tk.Label(nova, text="Canais do Youtube:")
        primeiro.place(x=0, y=0)

        link_guanabara = tk.Button(nova, background="#4946E2",text="Professor Guanabara", command=lambda: webbrowser.open('https://www.youtube.com/@cursoemvideo'))
        link_guanabara.place(x=0, y=20)

        link_hashtag = tk.Button(nova, background="#4946E2",text="HashTag Treinamentos", command=lambda: webbrowser.open('https://www.youtube.com/c/HashtagTreinamentos/videos'))
        link_hashtag.place(x=0, y=50)

        link_dunossauro = tk.Button(nova, background="#4946E2",text="Dunossauro", command=lambda: webbrowser.open('https://www.youtube.com/@Dunossauro'))
        link_dunossauro.place(x=0, y=80)

        link_otavio = tk.Button(nova, background="#4946E2",text="Otávio Miranda", command=lambda: webbrowser.open('https://www.youtube.com/@OtavioMiranda'))
        link_otavio.place(x=0, y=110)

        link_boson = tk.Button(nova, background="#4946E2",text="Boson Treinamentos", command=lambda: webbrowser.open('https://www.youtube.com/@bosontreinamentos'))
        link_boson.place(x=0, y=140)

        segundo = tk.Label(nova, text='Artigos/Sites:')
        segundo.place(x=520, y=0)

        link_udemy = tk.Button(nova, background="#D2E415",text="Udemy", command=lambda: webbrowser.open('https://www.udemy.com/pt/'))
        link_udemy.place(x=550, y=20)

        link_exercism = tk.Button(nova, background="#D2E415",text="Exercism", command=lambda: webbrowser.open('https://exercism.org/pt-BR'))
        link_exercism.place(x=542, y=50)

        link_codeacademy = tk.Button(nova, background="#D2E415",text="Code Academy", command=lambda: webbrowser.open('https://www.codecademy.com/learn/welcome-to-codecademy'))
        link_codeacademy.place(x=507, y=80)

        linkLearnPython = tk.Button(nova, background="#D2E415",text="Learn Python.org", command=lambda: webbrowser.open('https://learnpython.org/'))
        linkLearnPython.place(x=497, y=110)
        
        link_freecodecamp = tk.Button(nova, background="#D2E415",text="FreeCodeCamp", command=lambda: webbrowser.open('https://www.freecodecamp.org/'))
        link_freecodecamp.place(x=506, y=140)

        mensagem_traducao = tk.Label(nova,foreground="#C80606", text='Atenção, caso a página esteja em Inglês, use o traduzir automatico do Google.')
        mensagem_traducao.place(x=0, y=180)
        
    
    def funcionalidade_java(self):
        nova = tk.Toplevel(self.janela)
        nova.title("Aprenda Java")
        nova.geometry("600x200")
        primeiro = tk.Label(nova, text="Canais do Youtube:")
        primeiro.place(x=0, y=0)

        link_guanabara = tk.Button(nova, background="#4946E2",text="Professor Guanabara", command=lambda: webbrowser.open('https://www.youtube.com/@cursoemvideo'))
        link_guanabara.place(x=0, y=20)
        
        link_loiane= tk.Button(nova, background="#4946E2",text="Loiane Groner", command=lambda: webbrowser.open('https://www.youtube.com/watch?v=LnORjqZUMIQ&t=1s'))
        link_loiane.place(x=0, y=50)
        
        link_dev_dojo = tk.Button(nova, background="#4946E2",text="Dev Dojo", command=lambda: webbrowser.open('https://www.youtube.com/@DevDojoBrasil'))
        link_dev_dojo.place(x=0, y=80)
        
        link_FernandaKipper = tk.Button(nova, background="#4946E2",text="Fernanda Kipper", command=lambda: webbrowser.open('https://www.youtube.com/@kipperdev'))
        link_FernandaKipper.place(x=0, y=110)
        
        link_academiadosdev = tk.Button(nova, background="#4946E2",text="Academia dos Dev", command=lambda: webbrowser.open('https://www.youtube.com/@AcademiadosDevs'))
        link_academiadosdev.place(x=0, y=140)

        segundo = tk.Label(nova, text='Artigos/Sites:')
        segundo.place(x=520, y=0)
    
        link_udemy = tk.Button(nova, background="#DD0D18",text="Udemy", command=lambda: webbrowser.open('https://www.udemy.com/pt/'))
        link_udemy.place(x=550, y=20)
    
        link_programiz = tk.Button(nova, background="#DD0D18",text="Programiz", command=lambda: webbrowser.open('https://www.programiz.com/'))
        link_programiz.place(x=535, y=50)
    
        link_devjava = tk.Button(nova, background="#DD0D18",text="Dev Java", command=lambda: webbrowser.open('https://dev.java/'))
        link_devjava.place(x=543, y=80)
    
        linkw3school = tk.Button(nova, background="#DD0D18",text="W3 Schools", command=lambda: webbrowser.open('https://www.w3schools.com/'))
        linkw3school.place(x=527, y=110)
            
        link_freecodecamp = tk.Button(nova, background="#DD0D18",text="FreeCodeCamp", command=lambda: webbrowser.open('https://www.freecodecamp.org/'))
        link_freecodecamp.place(x=506, y=140)

        mensagem_traducao = tk.Label(nova,foreground="#C80606", text='Atenção, caso a página esteja em Inglês, use o traduzir automatico do Google.')
        mensagem_traducao.place(x=0, y=180)


    def funcionalidade_js(self):
        nova = tk.Toplevel(self.janela)
        nova.title("Aprenda JavaScript")
        nova.geometry("600x200")
        primeiro = tk.Label(nova, text="Canais do Youtube:")
        primeiro.place(x=0, y=0)

        link_guanabara = tk.Button(nova, background="#D2E415",text="Professor Guanabara", command=lambda: webbrowser.open('https://www.youtube.com/@cursoemvideo'))
        link_guanabara.place(x=0, y=20)
    
        link_mattheusbattisti = tk.Button(nova, background="#D2E415",text="Matheus Battisti", command=lambda: webbrowser.open('https://www.youtube.com/@MatheusBattisti'))
        link_mattheusbattisti.place(x=0, y=50)
    
        link_rafaellaballerini = tk.Button(nova, background="#D2E415",text="Rafaella Ballerini", command=lambda: webbrowser.open('https://www.youtube.com/watch?v=RjfhRZXB_U8&list=PLhkO7OMKgT_rRK3qvJsZAy3jrkupOxD_h'))
        link_rafaellaballerini.place(x=0, y=80)
        
        link_programacaoweb = tk.Button(nova, background="#D2E415",text="ProgramaçãoWeb", command=lambda: webbrowser.open('https://www.youtube.com/@programacaoweb'))
        link_programacaoweb.place(x=0, y=110)
        
        link_CFBCURSOS = tk.Button(nova, background="#D2E415",text="CFB Cursos", command=lambda: webbrowser.open('https://www.youtube.com/@cfbcursos'))
        link_CFBCURSOS.place(x=0, y=140)


        segundo = tk.Label(nova, text='Artigos/Sites:')
        segundo.place(x=520, y=0)
        
        link_udemy = tk.Button(nova, foreground="#FFF6F6", background="#000000",text="Udemy", command=lambda: webbrowser.open('https://www.udemy.com/pt/'))
        link_udemy.place(x=550, y=20)
        
        link_modernjs = tk.Button(nova, foreground="#FFF6F6", background="#000000",text="Modern JavaScript", command=lambda: webbrowser.open('https://javascript.info/'))
        link_modernjs.place(x=491, y=50)
        
        link_Coddytech = tk.Button(nova, foreground="#FFF6F6", background="#000000",text="Coddy Tech", command=lambda: webbrowser.open('https://coddy.tech/landing/pt/javascript'))
        link_Coddytech.place(x=524, y=80)
        
        linkw3school = tk.Button(nova,foreground="#FFF6F6", background="#000000",text="W3 Schools", command=lambda: webbrowser.open('https://www.w3schools.com/'))
        linkw3school.place(x=527, y=110)
                
        link_freecodecamp = tk.Button(nova,foreground="#FFF6F6", background="#000000",text="FreeCodeCamp", command=lambda: webbrowser.open('https://www.freecodecamp.org/'))
        link_freecodecamp.place(x=506, y=140)

        mensagem_traducao = tk.Label(nova,foreground="#C80606", text='Atenção, caso a página esteja em Inglês, use o traduzir automatico do Google.')
        mensagem_traducao.place(x=0, y=180)


    def funcionalidade_C(self):
        nova = tk.Toplevel(self.janela)
        nova.title("Aprenda C")
        nova.geometry("600x200")
        primeiro = tk.Label(nova, text="Canais do Youtube:")
        primeiro.place(x=0, y=0)    


        link_pxtutoriais = tk.Button(nova, background="#4946E2",text="Pixel Tutoriais", command=lambda: webbrowser.open('https://www.youtube.com/watch?v=Wal10kQKwAE'))
        link_pxtutoriais.place(x=0, y=20)

        link_dealunoparaaluno = tk.Button(nova, background="#4946E2",text="De aluno para aluno", command=lambda: webbrowser.open('https://www.youtube.com/@DeAlunoParaAluno'))
        link_dealunoparaaluno.place(x=0, y=50)

        link_programdesc = tk.Button(nova, background="#4946E2",text="Programação Descomplicada", command=lambda: webbrowser.open('https://www.youtube.com/user/progdescomplicada/playlists'))
        link_programdesc.place(x=0, y=80)

        link_ricardo = tk.Button(nova, background="#4946E2",text="Ricardo Antonello", command=lambda: webbrowser.open('https://www.youtube.com/watch?v=cGTFjX0CVZU'))
        link_ricardo.place(x=0, y=110)

        link_ppbinario = tk.Button(nova, background="#4946E2",text="Papo Binário", command=lambda: webbrowser.open('https://www.youtube.com/playlist?list=PLIfZMtpPYFP5qaS2RFQxcNVkmJLGQwyKE'))
        link_ppbinario.place(x=0, y=140)



        segundo = tk.Label(nova, text='Artigos/Sites:')
        segundo.place(x=520, y=0)
        
        link_udemy = tk.Button(nova, text="Udemy", command=lambda: webbrowser.open('https://www.udemy.com/pt/'))
        link_udemy.place(x=550, y=20)
          
        link_programiz = tk.Button(nova, text="Programiz", command=lambda: webbrowser.open('https://www.programiz.com/'))
        link_programiz.place(x=534, y=50)
          
        link_labexio = tk.Button(nova, text="Labex IO", command=lambda: webbrowser.open('https://labex.io/pt/learn/c'))
        link_labexio.place(x=543, y=80)
          
        linkw3school = tk.Button(nova, text="W3 Schools", command=lambda: webbrowser.open('https://www.w3schools.com/'))
        linkw3school.place(x=527, y=110)
                  
        clanglearning = tk.Button(nova, text="C-Lang Learning", command=lambda: webbrowser.open('https://c-lang-learning.com/pt/index.html'))
        clanglearning.place(x=500, y=140)
      
        mensagem_traducao = tk.Label(nova,foreground="#C80606", text='Atenção, caso a página esteja em Inglês, use o traduzir automatico do Google.')
        mensagem_traducao.place(x=0, y=180)
      
        

    def funcionalidade_assembly(self):
        nova = tk.Toplevel(self.janela)
        nova.title("Aprenda Assembly")
        nova.geometry("600x200")
        primeiro = tk.Label(nova, text="Canais do Youtube:")
        primeiro.place(x=0, y=0)   

        linkblau_araujo = tk.Button(nova, background="#9AA9C1",text="Blau Araujo", command=lambda: webbrowser.open('https://www.youtube.com/@debxp'))
        linkblau_araujo.place(x=0, y=20)

        link_coders = tk.Button(nova, background="#9AA9C1",text="Coders, Assemble!", command=lambda: webbrowser.open('https://www.youtube.com/watch?v=SItcC5j5KGo'))
        link_coders.place(x=0, y=50)

        link_fernandoanselmo = tk.Button(nova, background="#9AA9C1",text="Fernando Anselmo", command=lambda: webbrowser.open('https://www.youtube.com/watch?v=0lfikxs967c&list=PLxTkH01AauxRm0LFLlOA9RR5O6hBLqBtC'))
        link_fernandoanselmo.place(x=0, y=80)

        Pedro_Botelho = tk.Button(nova, background="#9AA9C1",text="Pedro Botelho", command=lambda: webbrowser.open('https://www.youtube.com/watch?v=oMvAPCbBi6s&list=PLSe9457zOLtxKIunClgzm9kqJYg67M5Cw'))
        Pedro_Botelho.place(x=0, y=110)

        link_manualdocodigo = tk.Button(nova, background="#9AA9C1",text="Manual do código", command=lambda: webbrowser.open('https://www.youtube.com/watch?v=WoOVbPnpyjk&list=PLLFRf_pkM7b6Vi0ehPPovl1gQ5ubHTy5P'))
        link_manualdocodigo.place(x=0, y=140)



        teste = 'ola mundo'
        teste2 = 'tchau mundo'






















        


























































teste = Programa()
teste.cabecalho()
teste.corpo()
teste.janela.mainloop()
        