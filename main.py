from Callcenter.dbsql import banking_data as bd
from pathlib import Path

BASE = Path("__file__").resolve().parent / "Callcenter/dataset/Banking_Call_Data.xlsx"
bd.tableBankingcalldata(BASE , "Bankin_call_data")