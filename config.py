import os
from dotenv import load_dotenv

load_dotenv('mena.env') 
# define Gemini api token
Gemini_api=os.environ["GENAI_TOKEN"] 
# define Roiuterai api token
Apify_api=os.environ["apify_token"]
