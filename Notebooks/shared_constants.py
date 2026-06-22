from enum import Enum


class TaskType(Enum):
    NER = "ner"

class DatasetName(Enum):
    Medmentions = "Ben10x/MedMentions-MTI881-NER"

class Datasplit(Enum):
    Train = "train"
    Test = "test"
    Validation = "validation"

##############################
# File paths #
##############################

class TaskFolder(Enum):
    Data = "/Volumes/cscie222_catalog/final_project/data"
    LandingZone = "/Volumes/cscie222_catalog/final_project/data/landing_zone"
    NER = "/Volumes/cscie222_catalog/final_project/data/landing_zone/ner"


def get_filename(dataset: DatasetName, datasplit: Datasplit):
    return f"{dataset.value.replace('/', '_')}_{datasplit.value}.parquet"

def get_folder_path(folder: TaskFolder, datasubset: Datasplit):
    match datasubset:
        case Datasplit.Train:
            return f"{folder.value}/train"
        case Datasplit.Test:
            return f"{folder.value}/test"
        case Datasplit.Validation:
            return f"{folder.value}/validation"
        case _:
            raise Exception(f"Invalid datasubset: {datasubset}")


def get_file_path(folderOrType: TaskFolder | TaskType, dataset: DatasetName, datasplit: Datasplit):
    taskFolder = None
    if isinstance(folderOrType, TaskFolder):
        taskFolder = folderOrType
    elif isinstance(folderOrType, TaskType):
        match folderOrType:
            case TaskType.NER:
                taskFolder = TaskFolder.NER
            case _:
                raise Exception(f"Invalid task type: {folderOrType}")
    else:
        raise Exception(f"Invalid folder or type: {folderOrType}")
    
    return f"{get_folder_path(taskFolder, datasplit)}/{get_filename(dataset, datasplit)}"


##############################
# Tables #
##############################

class DataTier(Enum):
    Bronze = "bronze"
    Silver = "silver"
    Gold = "gold"

def get_tablename(dataset: DatasetName, datasubset: Datasplit, tier: DataTier):
    """
    Tablename example: Ben10x_MedMentions-MTI881-NER_train_bronze
    """
    match tier:
        case DataTier.Bronze:
            return f"{dataset.value.replace('/', '_')}_{datasubset.value}_bronze"
        case _:
            raise Exception(f"Invalid set of args: dataset: {dataset}, datasubset: {datasubset}, tier: {tier}")
