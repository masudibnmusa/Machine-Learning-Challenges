from sklearn.model_selection import train_test_split
import pandas as pd 

def preprocess(df,target):
    
    df=df.copy()
    df["Age"] = df["Age"].fillna(df["Age"].median())
    df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])

    df = df[["Pclass", "Sex", "Age", "Fare", "Embarked", target]]

    df = pd.get_dummies(df,drop_first=True)

    x = df.drop(target, axis=1)
    y = df[target]

    return train_test_split(x,y,test_size=0.2,random_state=42)