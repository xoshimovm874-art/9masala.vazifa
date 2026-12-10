import requests
response = requests.get(
  'https://uselessfacts.jsph.pl/api/v2/facts/random?language=en',
  headers={'Authorization': "Bearer rc_live_c02b6c4815fe41dba3e9df6fb105f4b7"}
)
data = response.json()

print(data["text"])
