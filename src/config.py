from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
OUTPUT_DIR = ROOT_DIR / "outputs"

TRAIN_PATH = DATA_DIR / "train.csv"
TEST_PATH = DATA_DIR / "test.csv"
SUBMISSION_PATH = OUTPUT_DIR / "submission.csv"

TARGET_COL = "Survived"
ID_COL = "PassengerId"
RANDOM_STATE = 42
N_SPLITS = 5

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)