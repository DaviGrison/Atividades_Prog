#o programa cria um arquivo chamado disciplina.txt
#modo w (write) indica que dados serão gravados

arq= open("disciplina.txt","w")
arq.write('CETEC - técnico em informática\n')
arq.write('Disciplina: Programação Python\n')

#"fecha" o arquivo indicando que ele não será mais utilizado
arq.close()