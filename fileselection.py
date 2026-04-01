import pandas as pd
import os
from rich import print

def openfile(file_path):
    filename, file_extension = os.path.splitext(file_path)
    print(f"File extension: {file_extension}") 
    if file_extension == ".csv":
        print("Es un csv")
        try:
            df = pd.read_csv(file_path)
            print("df read")
        except:
            print(f"[red]Archivo no encontrado[/red]")
            return False
    elif file_extension == ".json":
        try:
            df = pd.read_json(file_path)
        except:
            print(f"[red]Archivo no encontrado[/red]")
            return False
    else:
        print(f"[red]Extension not supported, please use a csv or json[/red]")
        return False
    
    return df

