import requests

api_key = '22bb30905c6f4811b2669b92e61e8f6f'
url = (f"https://newsapi.org/v2/everything?q=tesla&"
       f"from=2025-12-04&sortBy=publishedAt&apiKey={api_key}")

# Make request
request = requests.get(url)

# Get a dictionary with data
content = request.json()

# Access the article titles and description
for article in content['articles']:
    print(article['title'])
    print(article['description'])
# print(content["articles"][0]["title"])