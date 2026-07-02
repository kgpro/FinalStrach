from datetime import datetime

import json

def count_time( target ):
    
    now = datetime.now()
    
    target = datetime.strptime(
        target,
        "%d/%m/%Y"
    )
    
    remaining = target - now
    
    days = remaining.days
    
    total_seconds = remaining.seconds
    
    
    hours = total_seconds // 3600

    minutes = (
        total_seconds % 3600
    ) // 60
    
    seconds = total_seconds % 60 
    
    return f"{days} Days {hours} Hours {minutes}:{seconds} Minutes"


def load_widget_data():
        
        with open("data.json" ,"r")  as file :
            
            return json.load(file)