import joblib

from src.ingestion import load_data
from src.preprocessing import preprocess
from src.train import train_model
from src.evaluate import evaluate_model

DATA_PATH = "Tatanic-Survival-Predicton/data/raw/titanic.csv"

df = load_data(DATA_PATH)

x_train, x_test, y_train, y_test = preprocess(df, "Survived")

model = train_model(x_train, y_train)


evaluate_model(model, x_test, y_test)