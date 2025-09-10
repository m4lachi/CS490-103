import requests
import json

# API endpoint
url = "https://student-info-api.netlify.app/.netlify/functions/submit_student_info"

# Your student information
data = {
    "UCID": "mz376",
    "first_name": "Michelle",
    "last_name": "Zambrano",
    "github_username": "m4lachi",
    "discord_username": "m4lach1_",
    "favorite_cartoon": "Steven Universe",
    "favorite_language": "Python",
    "movie_or_game_or_book": "The Witcher 3",
    "section": "103"
}

# Headers
headers = {"Content-Type": "application/json"}

# Send POST request
try:
    response = requests.post(url, headers=headers, data=json.dumps(data))

    print("Status Code:", response.status_code)
    print("Response Body:", response.text)

except requests.exceptions.RequestException as e:
    print("Error while sending request:", e)
