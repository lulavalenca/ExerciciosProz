class Bicicleta:
    def __init__(self, cor, modelo, ano, valor, aro=18):
        self.cor = cor
        self.modelo = modelo
        self.ano = ano
        self.valor = valor
        self.aro = aro

    def buzinar(self):
        print("Plim plim..")

    def parar(self):
        print("Parando a bicicleta...") 
        print("Bicicleta parada...")
    
    def correr(self):
        print("vrummmmmm....")

    #def __str__(self):
    #    return f"Bicicleta: cor={self.cor}, modelo={self.modelo}, ano={self.ano}, valor={self.valor}"   

    def trocar_marcha(nro_marcha):
        print(nro_marcha)
        print("Marcha trocada...")


    def __str__(self):
        return f"{self.__class__.__name__}: {','.join([f'{chave}={valor}' for chave, valor in self.__dict__.items()])}"


#B1 = Bicicleta("Azul", "caloi", 2024, 1200.00);
#B1.buzinar()
#B1.correr()
#B1.parar()
#print(B1.cor, B1.modelo, B1.ano, B1.valor)

B2 = Bicicleta("verde", "Monark", 2023, 880)
B2.trocar_marcha()
B2.correr()