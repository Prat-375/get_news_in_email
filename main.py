import requests, send_email, json

filepath = "secrets/secrets.json"
topic = "tesla"

with open(filepath) as json_file:
    json_data = json_file.read()

data = json.loads(json_data)

api_key = data["api_key"]
url = (data["core_url"] + data["topic"] + topic +
       data["filters"] + data["api_key"] + data["language"])

# Make request
request = requests.get(url)

# Get a dictionary with data
content = request.json()
email_message = []

# print(len(content["articles"]))

# Access the article titles and description
for article in content["articles"][:20]:
    email_message.append(str(article["title"]) + "\n"
                         + str(article["description"]) + "\n"
                         + str(article["url"]) + 2*"\n")

combined_email_message = ("Subject: Today's news\n".join(email_message)
                          .encode('ascii', 'ignore')
                          .decode('ascii'))

send_email.send_email(combined_email_message, data)
