import requests

ответ = requests.get("https://api.agify.io?name=Anna")
                     
print(ответ.status_code)

print (type(ответ))
