import requests

ответ = requests.get("https://api.agify.io?name=Anna")
                     
данные = ответ.json()


print (данные)
print(type(данные))
