import requests
from colorama import init, Fore, Style

init()

class UserClient():

    def __init__(self, base_url = "https://jsonplaceholder.typicode.com"):
        self.base_url = base_url

    def get_user_by_id(self, user_id):
        self.user_id = user_id

        url_request = self.base_url + f"/users/{self.user_id}"
        print(f"DEBUG: Requesting {url_request}")
        
        try:
            response = requests.get(url_request)
            if  response.status_code == 200:
                print(Fore.GREEN + f'Connection successful. Status Code: {response.status_code}' + Style.RESET_ALL)
                data_response = response.json()
                return data_response
            else: 
                return Fore.RED + f'⚠️ Server Error. Status: {response.status_code}' + Style.RESET_ALL
        except:
            return Fore.RED + f'Connection Failed. Status: {response.status_code}' + Style.RESET_ALL
            

my_class = UserClient()
print(my_class.get_user_by_id(1))

