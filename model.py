
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

data = {
    'Math': [80, 40, 60, 30, 90],
    'Science': [70, 50, 40, 60, 85],
    'English': [60, 65, 55, 45, 75],
    'Weak_Subject': ['None', 'Math', 'Science', 'Math', 'None']
}

df = pd.DataFrame(data)

X = df[['Math', 'Science', 'English']]
y = df['Weak_Subject']

model = DecisionTreeClassifier()
model.fit(X, y)

print("Enter your marks (out of 100):")
math = int(input("Math: "))
science = int(input("Science: "))
english = int(input("English: "))

prediction = model.predict([[math, science, english]])

print("\nWeak Subject Prediction:", prediction[0])

subjects = ['Math', 'Science', 'English']
marks = [math, science, english]

study_plan = sorted(zip(subjects, marks), key=lambda x: x[1])

