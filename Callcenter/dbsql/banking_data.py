import pandas as pd
from pathlib import Path
from . BancoDeDados import BancoDeDados
import logging
logging.basicConfig(level=logging.INFO)

def tableBankingcalldata(BASE: Path , tablename:str ):
    """Criando a tabela para a base aBanking_call_data no banco de dados"""
    db = BancoDeDados("BaseAnalitica")

    colunas_banking = {

        "age ": "INT" , 	
        "job" : "TEXT",
        "marital":"TEXT",	
        "education" : "TEXT",
        "default_banking" : "TEXT",
        "balance" : "FLOAT",
        "housing" : "TEXT",	
        "loan" : "TEXT",
        "contact":"TEXT",	
        "day" :"INT",
        "month":"TEXT",
        "duration": "INT",
        "campaign" : "INT",	
        "pdays" :"INT",
        "previous": "INT",	
        "poutcome":"",
        "y":"TEXT"

    }

    logger = logging.getLogger(__name__)
    db.createtable(tablename , columns=colunas_banking)
    #camada de tratativado arquivo excel
    
    df = pd.read_excel(BASE)
    df = df.rename(columns= {"default": "default_banking"})
    logger.info("Coluna renomeada")
    df.to_sql(
        name= tablename,
        con= db.getdb(),
        index= False,
        chunksize= 2000,
        if_exists="append"

    )
    
    logger.info("dado no banco")