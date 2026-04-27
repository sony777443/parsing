import requests

ответ = requests.get("https://api.agify.io?name=Anna&country_id=ru")             
данные = ответ.json()

имя = данные["name"]
возраст = данные["age"]
количество = данные["count"]

print (имя)
print (возраст)
print (количество)

