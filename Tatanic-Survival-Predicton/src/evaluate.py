from sklearn.metrics import accuracy_score,classification_report

def evaluate_model(model,x_test,y_test):
    prediction = model.predict(x_test)
    accuracy = accuracy_score(y_test,prediction)
    report = classification_report(y_test,prediction)
    print("Accurracy Score : ",accuracy)
    print("classification Score : ",report)