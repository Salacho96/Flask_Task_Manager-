# Flask_Event_Manager
todor is madeup with Flask

## Installation
1- Clone the repository

2- Change the directory.
cd flask-tasks-api

Once you have the repository localy, you are ready to setup the venev of  the app

### VENV SETUP
python3 -m venv flask-task
source flask-task/bin/activate   # Mac/Linux
env-todo\Scripts\activate 

### REQUIREMENTS SETUP
pip3 install -r requirements.txt

API Flask runs in http://127.0.0.1:5002

### OPEN THE SHELL
docker-compose up --build

### API DOCUMENTATION
The API is documented in POSTMAN and in the swagger.yaml

# USAGE
Please FORK the postman Collection from the todor Workspace into your personal Workspace, in that way if any change is made that will not affect others.

# UNIT TESTS
To run unit tests execute the following command when in flask-tasks-api directory
PYTHONPATH=. pytest -v
To look up the coverage of the tests please execute
PYTHONPATH=. pytest --cov=app app/tests/ --cov-report=term-missing
