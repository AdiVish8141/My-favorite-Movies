import requests
api_key = "825882c4"
response = requests.get(f"http://www.omdbapi.com/?apikey={api_key}&s=3 idiots")
# length = int(response.json()['totalResults'])
# for i in response.json()["Search"]:
    # print(i["Title"])
# title = (response.json()["Title"])
# year = response.json()["Year"]
# description = response.json()["Plot"]
# img_url = response.json()["Poster"]
# rating = response.json()["imdbRating"]
# print(title,year,description,img_url,rating)
print(response.json()["Search"][0])

