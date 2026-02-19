from apify_client import ApifyClient
from config import  Apify_api
import pandas as pd
def scrapefacebook(url,number_of_posts,newerthan,olderthan):
 client = ApifyClient(Apify_api)
 run_input ={
    "onlyPostsNewerThan": newerthan,
    "onlyPostsOlderThan": olderthan,
    "resultsLimit": number_of_posts,
    "startUrls": [
        {
            "url": url
        }
    ]
}

 run = client.actor("apify/facebook-posts-scraper").call(run_input=run_input)
 scrapped=[]
 for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    scrapped.append(item)
 scrapped=pd.DataFrame(scrapped)   
 return   scrapped 