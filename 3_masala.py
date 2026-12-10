import requests
response = requests.get(
  'http://transport.opendata.ch/v1/stationboard?station=Aarau&limit=10',
  headers={'Authorization': "Bearer rc_live_c02b6c4815fe41dba3e9df6fb105f4b7"}
)
data = response.json()

print(data["station"]["name"])
