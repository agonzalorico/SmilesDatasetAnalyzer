from rdkit import Chem
import pandas as pd
sanitized_list = []

def validate_smiles(smiles):
    try:
        mol = Chem.MolFromSmiles(smiles)
        if mol is None:
            return False
        canonical = Chem.MolToSmiles(mol, canonical=True)
        return canonical
    except:
        return False
def clean_df(df):    
    for i in df["Smiles"]:
        sanitized_smile = validate_smiles(i)
        if sanitized_smile == False:
            pass
        else:
            sanitized_list.append(sanitized_smile)
        df2 = pd.DataFrame({"Smiles":sanitized_list})
    return df2
