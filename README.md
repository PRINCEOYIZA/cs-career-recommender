# CS Career Recommender

A Flask-based web app that recommends tech careers to Computer Science students at Kano State Polytechnic.

## Setup

1. Requirement already satisfied: Flask==3.1.1 in c:\users\abdullahi\appdata\local\programs\python\python313\lib\site-packages (from -r requirements.txt (line 3)) (3.1.1)
Requirement already satisfied: Flask-MySQLdb==2.0.0 in c:\users\abdullahi\appdata\local\programs\python\python313\lib\site-packages (from -r requirements.txt (line 4)) (2.0.0)
Requirement already satisfied: gunicorn==23.0.0 in c:\users\abdullahi\appdata\local\programs\python\python313\lib\site-packages (from -r requirements.txt (line 5)) (23.0.0)
Requirement already satisfied: pandas==2.3.1 in c:\users\abdullahi\appdata\local\programs\python\python313\lib\site-packages (from -r requirements.txt (line 6)) (2.3.1)
Requirement already satisfied: scikit-learn==1.7.1 in c:\users\abdullahi\appdata\local\programs\python\python313\lib\site-packages (from -r requirements.txt (line 7)) (1.7.1)
Requirement already satisfied: blinker>=1.9.0 in c:\users\abdullahi\appdata\local\programs\python\python313\lib\site-packages (from Flask==3.1.1->-r requirements.txt (line 3)) (1.9.0)
Requirement already satisfied: click>=8.1.3 in c:\users\abdullahi\appdata\local\programs\python\python313\lib\site-packages (from Flask==3.1.1->-r requirements.txt (line 3)) (8.2.1)
Requirement already satisfied: itsdangerous>=2.2.0 in c:\users\abdullahi\appdata\local\programs\python\python313\lib\site-packages (from Flask==3.1.1->-r requirements.txt (line 3)) (2.2.0)
Requirement already satisfied: jinja2>=3.1.2 in c:\users\abdullahi\appdata\local\programs\python\python313\lib\site-packages (from Flask==3.1.1->-r requirements.txt (line 3)) (3.1.6)
Requirement already satisfied: markupsafe>=2.1.1 in c:\users\abdullahi\appdata\local\programs\python\python313\lib\site-packages (from Flask==3.1.1->-r requirements.txt (line 3)) (3.0.2)
Requirement already satisfied: werkzeug>=3.1.0 in c:\users\abdullahi\appdata\local\programs\python\python313\lib\site-packages (from Flask==3.1.1->-r requirements.txt (line 3)) (3.1.3)
Requirement already satisfied: mysqlclient>=2.2.0 in c:\users\abdullahi\appdata\local\programs\python\python313\lib\site-packages (from Flask-MySQLdb==2.0.0->-r requirements.txt (line 4)) (2.2.7)
Requirement already satisfied: packaging in c:\users\abdullahi\appdata\local\programs\python\python313\lib\site-packages (from gunicorn==23.0.0->-r requirements.txt (line 5)) (25.0)
Requirement already satisfied: numpy>=1.26.0 in c:\users\abdullahi\appdata\local\programs\python\python313\lib\site-packages (from pandas==2.3.1->-r requirements.txt (line 6)) (2.2.6)
Requirement already satisfied: python-dateutil>=2.8.2 in c:\users\abdullahi\appdata\local\programs\python\python313\lib\site-packages (from pandas==2.3.1->-r requirements.txt (line 6)) (2.9.0.post0)
Requirement already satisfied: pytz>=2020.1 in c:\users\abdullahi\appdata\local\programs\python\python313\lib\site-packages (from pandas==2.3.1->-r requirements.txt (line 6)) (2025.2)
Requirement already satisfied: tzdata>=2022.7 in c:\users\abdullahi\appdata\local\programs\python\python313\lib\site-packages (from pandas==2.3.1->-r requirements.txt (line 6)) (2025.2)
Requirement already satisfied: scipy>=1.8.0 in c:\users\abdullahi\appdata\local\programs\python\python313\lib\site-packages (from scikit-learn==1.7.1->-r requirements.txt (line 7)) (1.16.0)
Requirement already satisfied: joblib>=1.2.0 in c:\users\abdullahi\appdata\local\programs\python\python313\lib\site-packages (from scikit-learn==1.7.1->-r requirements.txt (line 7)) (1.5.1)
Requirement already satisfied: threadpoolctl>=3.1.0 in c:\users\abdullahi\appdata\local\programs\python\python313\lib\site-packages (from scikit-learn==1.7.1->-r requirements.txt (line 7)) (3.6.0)
Requirement already satisfied: colorama in c:\users\abdullahi\appdata\local\programs\python\python313\lib\site-packages (from click>=8.1.3->Flask==3.1.1->-r requirements.txt (line 3)) (0.4.6)
Requirement already satisfied: six>=1.5 in c:\users\abdullahi\appdata\local\programs\python\python313\lib\site-packages (from python-dateutil>=2.8.2->pandas==2.3.1->-r requirements.txt (line 6)) (1.17.0)  
2. Configure MySQL credentials in environment variables.  
3.  to run locally.

## Usage

1. Visit   
2. Fill out form → Get recommendation.
