import requests
response = requests.get(
  'https://api.dictionaryapi.dev/api/v2/entries/en/fart',
  headers={'Authorization': "Bearer rc_live_c02b6c4815fe41dba3e9df6fb105f4b7"}
)
data = response.json()

print(data)
