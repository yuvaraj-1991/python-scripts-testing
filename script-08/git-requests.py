#Here we will write our script

import requests
import json

# data = requests.get("https://api.github.com/repos/pallets/flask/issues")

try:
    open_issues_data = requests.get( "https://api.github.com/repos/pallets/flask/isues",
        params= {
            "state": "open",
            "per_page": 100
        },
        timeout=10
    ) 
    open_issues_data.raise_for_status()

    print("GitHub API request successful!!")

    response = open_issues_data.json()

except requests.exceptions.Timeout as err_t:
    print(f"Request Timed Out!! {err_t}")
except requests.exceptions.HTTPError as err_H:
    print(f"HTTP Error!! {err_H}")
except requests.exceptions.RequestException as err_R:
    print(f"Request Exception {err_R}")    



# print(open_issues_data.status_code)





# for res in response:
#     print("-"*50)
#     print(f" Issue Number {res["number"]}")
#     print(f" Title {res["title"]}")
#     print(f" User Name {res["user"]["login"]}")
