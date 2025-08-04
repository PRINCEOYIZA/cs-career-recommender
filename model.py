import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Static training dataset for CS careers
def train_model():
    data = {
        'gpa': [3.8, 3.0, 2.7, 3.5, 3.6, 3.2, 2.8],
        'area': [0, 1, 2, 4, 0, 5, 3],
        'programming': [5, 4, 3, 4, 4, 3, 4],
        'communication': [3, 4, 3, 4, 5, 4, 3],
        'problem_solving': [5, 4, 4, 4, 4, 4, 3],
        'interest_sw': [4, 5, 2, 3, 4, 3, 5],
        'interest_ai': [5, 2, 2, 3, 4, 3, 2],
        'interest_net': [2, 3, 5, 2, 2, 3, 2],
        'career': [
            'AI Engineer', 'Web Developer', 'Network Administrator',
            'Database Administrator', 'Data Analyst', 'Software Developer',
            'Mobile App Developer'
        ]
    }
    df = pd.DataFrame(data)
    X = df[['gpa', 'area', 'programming', 'communication', 'problem_solving',
            'interest_sw', 'interest_ai', 'interest_net']]
    y = df['career']

    model = DecisionTreeClassifier()
    model.fit(X, y)
    return model

# Predict based on latest model
def predict_career(input_list):
    model = train_model()
    return model.predict([input_list])[0]
