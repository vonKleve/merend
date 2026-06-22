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

class _TaskFolder(Enum):
    Data = "/Volumes/cscie222_catalog/final_project/data"
    LandingZone = "/Volumes/cscie222_catalog/final_project/data/landing_zone"
    NER = "/Volumes/cscie222_catalog/final_project/data/landing_zone/taskType=NER"


def _task_folder_from_type(task_type: TaskType):
    match task_type:
        case TaskType.NER:
            return _TaskFolder.NER
        case _:
            raise Exception(f"Invalid task type: {task_type}")

def get_filename(dataset: DatasetName, datasplit: Datasplit):
    return f"{dataset.value.replace('/', '_')}_{datasplit.value}.parquet"

def get_folder_path(task_type: TaskType, datasubset: Datasplit):
    folder = _task_folder_from_type(task_type)
    match datasubset:
        case Datasplit.Train:
            return f"{folder.value}/dataSplit=train"
        case Datasplit.Test:
            return f"{folder.value}/dataSplit=test"
        case Datasplit.Validation:
            return f"{folder.value}/dataSplit=validation"
        case _:
            raise Exception(f"Invalid datasubset: {datasubset}")


def get_file_path(task_type: TaskType, dataset: DatasetName, datasplit: Datasplit):
    return f"{get_folder_path(task_type, datasplit)}/{get_filename(dataset, datasplit)}"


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
