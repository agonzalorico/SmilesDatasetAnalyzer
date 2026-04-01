from rich import print
import typer
from fileselection import openfile
from validsmiles import clean_df
from RDKit_properties import get_df_properties

def run_pipeline(input_file, output_file):
    df = openfile(input_file)
    print(df)
    try:
        if df == False:
            print(f"[red]Program unable to find the file, please check the intoduced file name and extension are correct[/red]")
            return
    except:
        pass
    for i in df["Smiles"]:
        print(f"[red]{i}[/red]")
    
    df = clean_df(df)
    df = get_df_properties(df)
    df.to_csv(output_file, index=False)

    return df