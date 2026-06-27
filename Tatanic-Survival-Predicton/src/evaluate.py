from sklearn.metrics import accuracy_score

def evaluate_model(model,x_test,y_test):
    prediction = model.predict(x_test)
    accuracy = accuracy_score(y_test,prediction)
    print("Accurracy Score : ",accuracy)
    return accuracy