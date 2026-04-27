import requests

ответ = requests.get("https://api.agify.io?name=Anna&country_id=ru")             
данные = ответ.json()

имя = данные["name"]
возраст = данные["age"]
страна = данные["count"]

print (имя)
print (возраст)
print (страна)


if страна == "ru" :
    print(f"""{имя} From Russia""")
    
elif страна == "US" :
    print(f"""{имя} From America""")
     
elif страна == "helloworld" :
    print(f"""{имя} From helloworld""")     

else:
    print(f""" data not found""")  