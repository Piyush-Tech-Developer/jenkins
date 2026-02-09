import requests

jenkis_url = "http://localhost:8080"
job_name = "demo"
username = "Piyush"
jenkin_token = "11c1115d3372078a070e8148e14dd81ec1"

params = {
    "username":"Vikram",
    "task":"Deploy Code"

}

build_url = f"{jenkis_url}/job/{job_name}/buildWithParameters"

response = requests.post(build_url, auth=(username,jenkin_token),data=params)

print(response.status_code)