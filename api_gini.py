import requests

url = "https://api.worldbank.org/v2/en/country/all/indicator/SI.POV.GINI?format=json&date=2011:2020&per_page=32500&page=1"

response = requests.get(url)
data = response.json()

for item in data[1]:
    if item["country"]["value"] == "Argentina" and item["value"] is not None:
        valor = int(item["value"])
        print("Valor GINI:", valor)

        with open("gini.txt", "w") as f:
            f.write(str(valor))

        break #Se utiliza solo el primero
