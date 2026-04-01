from rdkit import Chem
from rdkit.Chem import Descriptors
from rdkit.Chem import rdMolDescriptors


def basic_properties(mol):
    molecularWeigth = Descriptors.MolWt(mol)
    logP = Descriptors.MolLogP(mol)
    hdonors = Descriptors.NumHDonors(mol)
    hacceptors = Descriptors.NumHAcceptors(mol)
    tpsa = rdMolDescriptors.CalcTPSA(mol)
    rotable_bonds = Descriptors.NumRotatableBonds(mol)
    heavyatoms = Descriptors.HeavyAtomCount(mol)
    if molecularWeigth<500 and logP<5 and hdonors <= 5 and hacceptors <10:
        lipinski = True
    else:
        lipinski = False

    d = {"Mw": molecularWeigth, "logP" :logP, "hdonors": hdonors, "hacceptors": hacceptors, "TPSA": tpsa,
          "rotable_bonds":rotable_bonds, "Heavy atoms": heavyatoms, "Lipinski":lipinski}
    return d

def get_df_properties(df):
    mw_list = []
    logp_list = []
    hdonors_list = []
    hacceptors_list = []
    tpsa_list = []
    rotable_bonds_list = []
    heavyatoms_list = []
    lipinski_list = []
    for i in df["Smiles"]:
        m = Chem.MolFromSmiles(i)
        properties = basic_properties(m)
        mw_list.append(properties["Mw"])
        logp_list.append(properties["logP"])
        hdonors_list.append(properties["hdonors"])
        hacceptors_list.append(properties["hacceptors"])
        tpsa_list.append(properties["TPSA"])
        rotable_bonds_list.append(properties["rotable_bonds"])
        heavyatoms_list.append(properties["Heavy atoms"])
        lipinski_list.append(properties["Lipinski"])

    df["Mw"] = mw_list
    df["LogP"] = logp_list
    df["hdonors"] = hdonors_list
    df["haccpetors"] = hacceptors_list
    df["TPSA"] = tpsa_list
    df["rotable bonds"] = rotable_bonds_list
    df["heavy atoms"] = heavyatoms_list
    df["Lipinski"] = lipinski_list
    
    return df