import pickle

with open("Model.pkl","rb") as file:
    model= pickle.load(file)
    

patient = [[1, 0, 23, 56, 120, 80, 0, 1, 150, 200]]


prediction = model.predict(patient)

print("Prediction:", prediction)
