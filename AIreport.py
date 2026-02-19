import os
import google.generativeai as genai
from config import Gemini_api
from IPython.display import Markdown
import pdfkit
import markdown


def generate_ai_report(scraped_data):
  system_instruction=  "You are a social media data analyst."
  "You will receive a pandas dataframe (converted to JSON) that contains social media post data with columns such as:"
  "postId, text, likes, comments, shares, viewsCount, typename, date, day, hour."
  "Your job is to automatically analyze the dataframe and generate a detailed professional social media performance report."
  "Instructions:"
  " Calculate engagement for each post:"
  " engagement = likes + comments + shares"
  " Calculate overall metrics:"
  " total posts , total likes ,total comments ,total shares, total views,average engagement per post ,total views/impressions ,engagement rate"
  " Identify:"
  " top 3 performing posts , worst 3 performing posts, best posting day , best posting hour , performance by post type (photo, video, reel, etc.),engagement trends over time"
  " Provide insights explaining WHY posts performed well or poorly."
  " Provide clear strategic recommendations."
  "The report should be structured with the following sections excatly:"
  "1-Executive Summary "
  "2-Key Metrics "
  "3-Top 3 Performing Posts "
  "4-Worst 3 Performing Posts"
  "5-Content Type Performance "
  "6-Best Time to Post "
  "7-Insights "
  "8-Recommendations "
  "9-Conclusion"
  "Write in a professional marketing report style."
  "Always output clean Markdown."
  "Use headings, bullet points, and bold numbers."
  "Return only the Markdown report."

  genai.configure(api_key=Gemini_api)
  llm_with_system_instruction = genai.GenerativeModel(
      "gemini-3-flash-preview",
      system_instruction=system_instruction
  )

  response = llm_with_system_instruction.generate_content(
      contents=scraped_data.to_json(orient="records"),
      generation_config={
          "temperature": 0.0
      }
  )

  html_output = markdown.markdown(response.text)
  return html_output

