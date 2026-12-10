#Here we will write our script

import json


def load_data_cleanup_data():    
    try:
        with open('config/cleanup_config.json', 'r') as fil:
            try:
                cleanup_data = json.load(fil)
                return cleanup_data
            except json.JSONDecodeError as exc:
                raise ValueError("Cleanup configuration contains invalid JSON") from exc
    except FileNotFoundError as exc:
        raise FileNotFoundError ("Cleanup Configuration file not found") from exc      

# print(load_data_cleanup_data())    

clean_up_data = load_data_cleanup_data()

required_keys = [
    "log_directory",
    "archive_directory",
    "retention_days",
    "archive_format",
    "delete_after_verification",
    "report_directory",
    "test-key"
]

# print(type(clean_up_data))

#we are verifying requiredkeys with config data

missing_list = []

# for key in required_keys:
#     if key in clean_up_data:
#         print("Found")        
#     else:
#         print("Not found")     
#         missing_list.append(key)

# print(f"All Missing Keys : {missing_list} ")

for key,value in clean_up_data.items():
    if key == "log_directory":
        isinstance(value, str)
    elif key == "archive_directory":
        isinstance(value,str)
    elif key == "retention_days":
        isinstance(value,int)    
    elif key == "archive_format":
        isinstance(value,str)    
    elif key == "delete_after_verification":
        isinstance(value,bool)      
    elif key == "report_directory":
        isinstance(value,str)