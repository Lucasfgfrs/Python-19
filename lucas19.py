class Aprendizado:
    def __init__(self):
        self.public = 'que pode ser usado livre mente no código'
        self._protected = 'que pode ser acessado na própria classe e em subclasses, mas o underline avisa que é “para uso interno”.'
        self.__private = 'que só pode ser acessado dentro da classe onde foi criado.'  

    def mostrar(self):
        print('Isso  "public" significa ', self.public)
        print('Isso "_protected" significa ', self._protected)
        print('Isso "__private" significa ', self.__private)


a = Aprendizado()
a.mostrar()  

