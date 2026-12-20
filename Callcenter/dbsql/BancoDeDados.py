import sqlite3



class BancoDeDados :
    """
     o banco de dados para tratar dados do projeto
    """
    def __init__(self , nome):
        self.db = sqlite3.connect(f"{nome}.db")

    def getdb(self) -> sqlite3.connect:
        """retorna db object connection"""
        return self.db
     
    def columns_str(self, lista:list) -> str:
        """Transforma uma lista em string valida para criar tables"""
        x=0
        values = ""
        for e in lista:
            x+=1           
            if x ==len(lista)  :
                values+=f"{e}  {lista[e]}"
            else :
                values+=(f"{e}  {lista[e]},")
        return values

    def values_str(self, lista:list) -> str:
        """Transforma uma lista em string valida para criar tables"""
        x=0
        values = ""
        for e in lista:
            x+=1
            if x ==len(lista)  :
                values+=f"{e}  {lista[e]}"
            else :
                values+=(f"{e}  {lista[e]},")
        return values            

    def createtable(self ,tablename, columns):
        """CRIANDO TABELAS NO BANCO DE DADOS"""
        columns_str = self.columns_str(columns)

        cursor = self.db.cursor()
        cursor.execute(
            f"""
                CREATE TABLE IF NOT EXISTS {tablename} (
                    {columns_str}
                )
            """
        )
        self.db.commit()
        cursor.close()
        

    def droptable(self ,tablename):
        """comando para destruir tabelas"""
        cursor = self.db.cursor()
        cursor.execute(
            f"""
                DROP TABLE IF EXISTS {tablename} 
            """
        )
        self.db.commit()
        cursor.close()
