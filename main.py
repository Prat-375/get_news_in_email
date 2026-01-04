import requests, send_email, json

filepath = "secrets/secrets.json"

with open(filepath) as json_file:
    json_data = json_file.read()

data = json.loads(json_data)

api_key = data["api_key"]
url = data["url"] + data["api_key"]

# Make request
request = requests.get(url)

# Get a dictionary with data
content = request.json()
email_message = []

# Access the article titles and description
for article in content["articles"]:
    email_message.append(str(article["title"]) + "\n"
                         + str(article["description"]) + "\n")

combined_email_message = ("\n".join(email_message)
                          .encode('ascii', 'ignore')
                          .decode('ascii'))

send_email.send_email(combined_email_message, data)
