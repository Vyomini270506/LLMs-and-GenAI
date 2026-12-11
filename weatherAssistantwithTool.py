import os
from dotenv import load_dotenv
from groq import Groq
import json
import requests
import pprint 
load_dotenv()
client = Groq(
    api_key = os.getenv('GROQ')
)

def get_weather(location):
 api_key = os.getenv('WEATHER_API_KEY')
 url = f"http://api.openweathermap.org/data/2.5/weather?q={location}&units=metric&appid={api_key}"
 response = requests.get(url)
 data = response.json()

 if data["cod"] == 200:
   return {
     "location": location,
     "temperature": data["main"]["temp"],
     "description": data["weather"][0]["description"]
   }
 else:
   return {"Oops! Something went wrong."}

tools = [
  {
    "type": "function",
    "function": {
      "name": "get_weather",
      "description": "Get current weather for a city",
      "parameters": {
        "type": "object",
        "properties": {
          "location": {
            "type": "string",
            "description": "City name like Mumbai, London"
            }
            },
      "required": ["location"]
           }
       }
   }
]

llm_messages = [
  {
    "role": "system",
    "content": "You are a weather assistant. Use get_weather function when asked about weather."
  },
  {
    "role": "user",
    "content": "What's the weather in Mumbai?"
  }
]

response = client.chat.completions.create(
  model="openai/gpt-oss-120b",
  messages=llm_messages,
  tools=tools,
  tool_choice="auto"
)
# print(response)
# message = response.choices[0].message
# args = json.loads(message.tool_calls[0].function.arguments)

# result = get_weather(**args)

# print(result["temperature"], "°C")


result = get_weather("Mumbai")
print(result["temperature"])