from datetime import datetime

def currentDate():
    current_date = datetime.now().strftime("%H:%M:%S")
    print(current_date)