import streamlit as st
import pandas as pd
import datetime

from facebookscrapper import scrapefacebook
from createdataset import creatdataset
from analysis import analysis
from AIreport import generate_ai_report
from generatereport import generatereport
st.set_page_config(page_title="Facebook Analytics AI", layout="wide")

st.title(" Facebook Analytics :female_detective: AI Report Generator :computer:")

# =============================
# INPUT
# =============================
with st.form("Facebook Analytics AI"):

  url = st.text_input("Facebook page URL :memo:")
  num_posts = st.number_input("Maximum number of posts", min_value=5, max_value=200, value=20)
  newerthan = st.date_input("Posts from :date: ", datetime.date(2019, 7, 6))
  olderthan = st.date_input("Posts to :date:", datetime.date(2019, 7, 6))

  submitted = st.form_submit_button("Generate Report")
if submitted:
    if not url or not url.startswith("http"):
        st.error("Please enter a valid Facebook URL (starting with http:// or https://)")
    else :
      try: 
          with st.spinner("Scraping posts :mag_right: ..."):
            scrapped = scrapefacebook(url, num_posts,newerthan,olderthan)
            st.success("Scraping done :heavy_check_mark:")
            st.dataframe(scrapped.head(2))
            scraped_data=creatdataset(scrapped)
            st.success("Creating Dataset done :heavy_check_mark:")
            st.dataframe(scraped_data.head(2))
          with st.spinner("Analyzing data :keyboard:..."):
            Top_3_engaged_posts ,lowest_3_engaged_posts ,best_hour,max_value ,worst_hour,min_value=analysis(scraped_data)
            st.success("Analyzing done :heavy_check_mark:") 
          with st.spinner("Analyzing using AI  :gem:") : 
            html_output=generate_ai_report(scraped_data)
            st.success("Analyzing using AI done :heavy_check_mark:") 
        
          with st.spinner(" Generating PDF Report :scroll:..."):
            report_pdf = generatereport(
                    url, 
                    num_posts,
                    newerthan,
                    olderthan, 
                    scraped_data, 
                    Top_3_engaged_posts, 
                    lowest_3_engaged_posts, 
                    best_hour, 
                    max_value, 
                    worst_hour, 
                    min_value,
                    html_output
                )
                
            st.success("Report successfully generated :heavy_check_mark:")

            st.download_button(
                      label=" Download PDF Report :scroll:",
                      data=report_pdf,
                      file_name="facebook_performance_report.pdf",
                      mime="application/pdf"
                  )
            scrapped_=scrapped.to_csv().encode("utf-8")
      
            st.download_button(
                      label=" Download Scrapped data :chart_with_upwards_trend:",
                      data=scrapped_,
                      file_name="scrapped_.csv",
                      mime="text/csv"
                  )
      except Exception as e:
          st.error(f"An error occurred: {e}")

 