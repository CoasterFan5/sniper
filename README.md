# sniper
Your best moments happen without you knowing

## Installing
Ensure you have python > 3.12, 
Run the following: 
```
pip3 install -r requirements.txt
```

## Run the thing
(from root)
```
python3 ./Sniper_app/manager.py makemigrations
python3 ./Sniper_app/manager.py migrate
python3 ./Sniper_app/manager.py runserver
```

## Create a super user 
```
python3 ./Sniper_app/manager.py createsuperuser
```
