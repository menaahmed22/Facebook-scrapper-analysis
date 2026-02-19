import pandas as pd
def creatdataset(scrapped):
  scraped_data = scrapped[['postId','url','time','text','likes','comments','shares']]
  #get posts type
  scraped_data['typename'] = scrapped['media'].apply(lambda x: x[0].get('__typename') if isinstance(x, list) and len(x) > 0 and isinstance(x[0], dict) else '0')
  scraped_data = scraped_data.fillna(0)
  for col in ['likes', 'comments', 'shares']:
    if col in scraped_data.columns:
        scraped_data[col] = scraped_data[col].astype(int)
  
  scraped_data['typename'] = scraped_data['typename'].replace(0, 'text')
  #convert post time zone to egypt time zone
  scraped_data['Egypt_time'] = pd.to_datetime(scraped_data['time']) + pd.Timedelta(hours=2)
  scraped_data = scraped_data.drop(columns=['time'])
  #spliting post time
  scraped_data['month'] = scraped_data['Egypt_time'].dt.month
  scraped_data['day'] = scraped_data['Egypt_time'].dt.day
  scraped_data['day_month'] = scraped_data['month'].astype(str) + '-' + scraped_data['day'].astype(str)
  scraped_data['hour'] = scraped_data['Egypt_time'].dt.hour
  scraped_data['engagments'] = scraped_data['likes'] + scraped_data['comments'] + scraped_data['shares']

  return scraped_data