# VITYARTHI-PROJECT
# NAME - NILANJANA 
# REGISTRATION NUMBER - 25BCE11181
📘 AI Smart Study Planner
# Overview
The AI Smart Study Planner is a simple machine learning-based application that helps students identify their weak subject based on their marks. It uses a Decision Tree Classifier to analyze performance in different subjects and predict the subject that needs improvement.
# Features
Takes student marks as input (Math, Science, English)
Uses machine learning for prediction
Identifies weak subject automatically
Simple and easy-to-use command-line interface
 Technologies Used
Python
Pandas
Scikit-learn (DecisionTreeClassifier)
# Working of the Model
A dataset is created with marks in:
Math
Science
English
Each entry is labeled with a Weak Subject
The data is converted into a DataFrame
Features (X):
Math, Science, English
Target (y):
Weak Subject
A Decision Tree Classifier is trained using this data
The user enters marks
The model predicts the weak subject
# Sample Input & Output
Input:

Enter your marks (out of 100):
Math: 50
Science: 60
English: 80
Output:

Weak Subject Prediction: Math
 Note
A warning may appear:

X does not have valid feature names
This happens because the model was trained with column names but prediction input does not include them. It does not affect the output.
# Future Scope
Add more subjects (like Computer Science, Physics, etc.)
Improve dataset for better accuracy
Create a GUI or web app
Provide personalized study plans
Track student progress over time
# Conclusion
This project demonstrates how machine learning can be used in education to help students identify their weak areas. It is a beginner-friendly AI project that shows the practical use of classification algorithms in real life.
