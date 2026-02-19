from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer ,Image ,Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import PageBreak
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
import datetime
from io import BytesIO

def generatereport(url,number_of_posts,newerthan,olderthan,scraped_data,Top_3_engaged_posts ,lowest_3_engaged_posts ,best_hour,max_value ,worst_hour,min_value,html_output):

  now_time = datetime.datetime.now()

  # doc = SimpleDocTemplate("facebook_performance_report.pdf")
  # styles = getSampleStyleSheet()
  # social_story = []
  buffer = BytesIO()   # ← create in-memory buffer
  doc = SimpleDocTemplate(buffer, pagesize=letter)
  styles = getSampleStyleSheet()
  social_story = []
  #page_1
  social_story.append(Paragraph("Social Media Performance Report", styles["Heading1"]))
  social_story.append(Paragraph(f"This Report is for {url} page", styles["Heading3"]))
  social_story.append(Paragraph(f"This Report is for last {number_of_posts} posts", styles["Heading3"]))
  social_story.append(Paragraph(f"This Report is generated on {now_time} ", styles["Heading3"]))
  social_story.append(Paragraph(f"This Report covered the period from {newerthan} to {olderthan}  ", styles["Heading3"]))


  social_story.append(Spacer(1, 12))
  social_story.append(PageBreak())


  #page_2
  social_story.append(Paragraph("Analysis", styles["Heading2"]))
  social_story.append(Paragraph("Likes", styles["Heading3"]))
  social_story.append(Paragraph(f"The Total number of likes : {str(scraped_data['likes'].sum())}", styles["Normal"]))
  social_story.append(Paragraph("The Distribution of Likes " , styles["Normal"]))
  img_path = "/content/Distribution of likes.png"
  img = Image(img_path, width=7*inch, height=3*inch)
  social_story.append(img)
  social_story.append(Spacer(1, 0.2*inch))
  social_story.append(PageBreak())


  #page_3
  social_story.append(Paragraph("Comments", styles["Heading3"]))
  social_story.append(Paragraph(f"The Total number of Comments : {str(scraped_data['comments'].sum())}", styles["Normal"]))
  social_story.append(Paragraph("The Distribution of Comments " , styles["Normal"]))
  img_path = "/content/Distribution of Comments.png"
  img = Image(img_path, width=7*inch, height=3*inch)
  social_story.append(img)
  social_story.append(Spacer(1, 0.2*inch))
  social_story.append(PageBreak())

  #page_4
  social_story.append(Paragraph("Shares", styles["Heading3"]))
  social_story.append(Paragraph(f"The Total number of Shares : {str(scraped_data['shares'].sum())}", styles["Normal"]))
  social_story.append(Paragraph("The Distribution of Shares " , styles["Normal"]))
  img_path = "/content/Distribution of Shares.png"
  img = Image(img_path, width=7*inch, height=3*inch)
  social_story.append(img)
  social_story.append(Spacer(1, 0.2*inch))
  social_story.append(PageBreak())

  #page_5

  img_path = "/content/frequency_post_per_day.png"
  img = Image(img_path, width=10*inch, height=3*inch)
  social_story.append(Paragraph("The Freuency of posts per day", styles['Heading3']))
  social_story.append(img)
  social_story.append(Spacer(1, 0.2*inch))
  social_story.append(PageBreak())

  #page_6

  img_path = "/content/Post type distrbution.png"
  img = Image(img_path, width=13*inch, height=6*inch)
  social_story.append(Paragraph(" The Posts' types distrbution", styles['Heading3']))
  social_story.append(img)
  social_story.append(Spacer(1, 0.2*inch))
  social_story.append(PageBreak())

  #page_7
  img_path = "/content/Average Type post engaged .png"
  img = Image(img_path, width=10*inch, height=4*inch)
  social_story.append(Paragraph("Average Type post engagments", styles['Heading3']))
  social_story.append(img)
  social_story.append(Spacer(1, 0.2*inch)) # Add some vertical space
  social_story.append(PageBreak())


  #page_8
  img_path = "/content/Post Performance.png"
  img = Image(img_path, width=10*inch, height=4*inch)
  social_story.append(Paragraph("Post Performance: Likes vs Comments vs Shares", styles['Heading3']))
  social_story.append(img)
  social_story.append(Spacer(1, 0.2*inch)) # Add some vertical space
  social_story.append(PageBreak())


  #page_9
  social_story.append(Paragraph("Top engaged post ", styles['Heading3']))
  social_story.append(Paragraph("Number of likes ", styles['Normal']))
  social_story.append(Paragraph(str(Top_3_engaged_posts['likes'].iloc[0]), styles['Normal']))
  social_story.append(Paragraph("Number of comments ", styles['Normal']))
  social_story.append(Paragraph(str(Top_3_engaged_posts['comments'].iloc[0]), styles['Normal']))
  social_story.append(Paragraph("Number of shares ", styles['Normal']))
  social_story.append(Paragraph(str(Top_3_engaged_posts['shares'].iloc[0]), styles['Normal']))
  social_story.append(Paragraph("post link ", styles['Normal']))
  social_story.append(Paragraph(str(Top_3_engaged_posts['url'].iloc[0]), styles['Normal']))
  social_story.append(Paragraph(f"\n\n\n As per analytics Best hour for post is {best_hour} which comes with {max_value} engagements \n\n\n", styles['Heading3'],))

  #page_10
  social_story.append(Paragraph("lowest engaged post ", styles['Heading3']))
  social_story.append(Paragraph("Number of likes ", styles['Normal']))
  social_story.append(Paragraph(str(lowest_3_engaged_posts['likes'].iloc[0]), styles['Normal']))
  social_story.append(Paragraph("Number of comments ", styles['Normal']))
  social_story.append(Paragraph(str(lowest_3_engaged_posts['comments'].iloc[0]), styles['Normal']))
  social_story.append(Paragraph("Number of shares ", styles['Normal']))
  social_story.append(Paragraph(str(lowest_3_engaged_posts['shares'].iloc[0]), styles['Normal']))
  social_story.append(Paragraph("post link ", styles['Normal']))
  social_story.append(Paragraph(str(lowest_3_engaged_posts['url'].iloc[0]), styles['Normal']))
  social_story.append(Paragraph(f"\n\n\n As per analytics Worst hour for post is {worst_hour} which comes with {min_value} engagements\n\n\n", styles['Heading3']))
  social_story.append(PageBreak())

  # page_11
  report_text = html_output
  for line in report_text.split("\n"):
      social_story.append(Paragraph(line, styles["Normal"]))
      social_story.append(Spacer(1, 8))

  social_story.append(Paragraph(f"\n\n\n This report is designed and generated by Eng: Mena Allah Ahmed \n\n\n", styles['Heading3']))

  doc.build(social_story)
  buffer.seek(0)
  return buffer.getvalue() 