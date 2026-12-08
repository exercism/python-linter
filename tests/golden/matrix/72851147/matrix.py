class Matrix:
    def __init__(self, matrix_string):
        self.matrix_string=matrix_string
        
    def row(self, index):
        self.create_matrix()
        return self.contenedor[index-1]
    
    def column(self, index):
        self.create_matrix()
        columna = []
        
        for fila in self.contenedor:
            columna.append(fila[index-1])
        return columna

    def create_matrix(self):
        self.contenedor=[]
        txt=self.matrix_string.split("\n")
        for datos in txt:
            lista = datos.split()
            for n in range (0,len(lista)):
                lista[n]=int(lista[n])
            self.contenedor.append(lista)