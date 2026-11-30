import json

import requests

AVIATION_STACK_API = "20e2f0b2ad8b73304eed90f4fffba6dc"

def writeToFile(response):
    with open("../logs/flightDifferences.txt", "a+") as file:
        responseDump = json.dumps(response)
        file.write(responseDump)

urlList = [
    f"https://api.aviationstack.com/v1/flights?access_key={AVIATION_STACK_API}",
]

apiResult = requests.get(urlList[0])

apiResponse = apiResult.json()

writeToFile(apiResponse)



print(apiResponse)
