from rich import print
import typer
from fileselection import openfile
from validsmiles import clean_df
from RDKit_properties import get_df_properties
from pipeline import run_pipeline
app = typer.Typer()

@app.command()
def get_help():
    pass
@app.command()
def selectfile(input_file:str, output_file:str):
    run_pipeline(input_file, output_file)

if __name__ == "__main__":
    app()