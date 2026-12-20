"""
modulo que sobe dados para sqlite
"""
from pathlib import Path
import sqlite3
BASE_dir = Path("__file__").resolve().parent

cx = sqlite3.connect("test.db")  # test.db will be created or opened
print(BASE_dir)

cx.cursor().execute(

    """
    CREATE TABLE IF NOT EXISTS vendas(
        ID INT ,
        produto TEXT,
        quant INT 
    )
"""
)

cx.cursor().execute(

    """
    INSERT INTO vendas (
        ID ,
        produto ,
        quant  
    )
    VALUES(
        1, 'caixa de ferramentas' , 25
    )
"""
)
cx.commit()
cx.close()