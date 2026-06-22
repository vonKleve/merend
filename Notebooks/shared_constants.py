from enum import Enum


class DatasetName(Enum):
    Medmentions = "Ben10x/MedMentions-MTI881-NER"

class DataSplitName(Enum):
    Train = "train"
    Test = "test"
    Validation = "validation"

class TaskFolder(Enum):
    Data = "/Volumes/cscie222_catalog/final_project/data"
    LandingZone = "/Volumes/cscie222_catalog/final_project/data/landing_zone"
    NER = "/Volumes/cscie222_catalog/final_project/data/landing_zone/ner"


def get_folder_path(folder: TaskFolder, datasubset: DataSplitName):
    match datasubset:
        case DataSplitName.Train:
            return f"{folder.value}/train"
        case DataSplitName.Test:
            return f"{folder.value}/test"
        case DataSplitName.Validation:
            return f"{folder.value}/validation"
        case _:
            raise Exception(f"Invalid datasubset: {datasubset}")


def get_filename(dataset: DatasetName, datasplit: DataSplitName):
    return f"{dataset.value.replace('/', '_')}_{datasplit.value}.parquet"


class DataTier(Enum):
    Bronze = "bronze"
    Silver = "silver"
    Gold = "gold"

def get_tablename(dataset: DatasetName, datasubset: DataSplitName, tier: DataTier):
    """
    Tablename example: Ben10x_MedMentions-MTI881-NER_train_bronze
    """
    match tier:
        case DataTier.Bronze:
            return f"{dataset.value.replace('/', '_')}_{datasubset.value}_bronze"
        case _:
            raise Exception(f"Invalid set of args: dataset: {dataset}, datasubset: {datasubset}, tier: {tier}")
