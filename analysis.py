import numpy as np
import matplotlib.pyplot as plt
# %matplotlib inline
def analysis(scraped_data):
  Total_posts=len(scraped_data)
  Total_engagments=int(scraped_data['likes'].sum()+scraped_data['comments'].sum()+scraped_data['shares'].sum())
  # Total_impressions=int(scraped_data['viewsCount'].sum())
  #likes distribution
  plt.figure()
  scraped_data.boxplot(column='likes')
  plt.title('Distribution of Likes')
  plt.ylabel('Number of Likes')
  plt.savefig('Distribution of likes.png')
  #comments distribution
  plt.figure()
  scraped_data.boxplot(column='comments')
  plt.title('Distribution of Comments')
  plt.ylabel('Number of Comments')
  plt.savefig('Distribution of Comments.png')
  #shares distribution
  plt.figure()
  scraped_data.boxplot(column='shares')
  plt.title('Distribution of Shares')
  plt.ylabel('Number of Shares')
  plt.savefig('Distribution of Shares.png')
  # Plot the frequency counts

  Post_type_distrbution=scraped_data.groupby(by="typename")["postId"].count()
  Post_type_distrbution
  plt.figure(figsize=(20, 6))  # Adjust the figure size
  Post_type_distrbution.plot(kind='pie', autopct='%1.1f%%')
  plt.title('Post type distrbution')
  plt.savefig('Post type distrbution.png')
  # PlotAverage Type post engaged counts
  avr_per_Type_post_engaged = scraped_data.groupby(by="typename")["engagments"].sum()/scraped_data.groupby(by="typename")["postId"].count()
  plt.figure(figsize=(20, 6))  # Adjust the figure size
  avr_per_Type_post_engaged.plot(kind='bar')
  plt.xlabel('Type')
  plt.ylabel('Number of engagments')
  plt.title('Average Type post engaged ')
  plt.savefig('Average Type post engaged .png')
  # Plot the Frequency of posts per day
  Posts_per_day = scraped_data.groupby(by="day_month")["postId"].count()
  plt.figure(figsize=(20, 6))  # Adjust the figure size
  Posts_per_day.plot(kind='bar')
  plt.xlabel('Day')
  plt.ylabel('Posts')
  plt.title('Frequency of posts per day')
  plt.savefig('frequency_post_per_day.png')
  #Post Performance: Likes vs Comments vs Shares
  x = np.arange(len(scraped_data))   # positions
  width = 0.25             # bar width

  plt.figure(figsize=(12,6))
  plt.bar(x - width, scraped_data["likes"], width, label="Likes")
  plt.bar(x, scraped_data["comments"], width, label="Comments")
  plt.bar(x + width, scraped_data["shares"], width, label="Shares")

  plt.xlabel("Post ID")
  plt.ylabel("Count")
  plt.title("Post Performance: Likes vs Comments vs Shares")
  plt.xticks(x, scraped_data["day_month"], rotation=45)
  plt.legend()
  plt.savefig('Post Performance.png')
  #Highest post engagments
  column_to_check = ['engagments']
  Top_3_engaged_posts = scraped_data.nlargest(3, column_to_check)
  #Lowest post engagments
  column_to_check = ['engagments']
  lowest_3_engaged_posts = scraped_data.nsmallest(3, column_to_check)
  hourly = scraped_data.groupby("hour")["engagments"].sum()
  best_hour = hourly.idxmax()
  max_value = hourly.max()
  worst_hour = hourly.idxmin()
  min_value = hourly.min()

  return Top_3_engaged_posts ,lowest_3_engaged_posts ,best_hour,max_value ,worst_hour,min_value
