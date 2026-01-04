import requests
import send_email

api_key = "22bb30905c6f4811b2669b92e61e8f6f"
url = (f"https://newsapi.org/v2/everything?q=tesla&from=2025-12-04" \
       f"&sortBy=publishedAt&apiKey={api_key}")
email = {"title":"","description":""}

# Make request
request = requests.get(url)

# Get a dictionary with data
content = request.json()
email_message = []
# Access the article titles and description

for article in content["articles"]:
    email["title"] = article["title"]
    email["description"] = article["description"]
    email_message.append(str(email["title"]) + "\n"
                         + str(email["description"]) + "\n")

combined_email_message = ("\n".join(email_message)
                          .encode('ascii', 'ignore')
                          .decode('ascii'))

# print(combined_email_message)
send_email.send_email(combined_email_message)


# email_message = "Prateek is bad" + "\n" + "Not true"
# send_email.send_email(email_list)