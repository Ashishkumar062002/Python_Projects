import smtplib

my_email="ashishkumar0682002@gmail.com"
password_send="veiv ypxr rwoy cbgp"
connection=smtplib.SMTP("smtp.gmail.com")
connection.starttls()
connection.login(user=my_email,password=password_send) 

connection.sendmail(from_addr=my_email,to_addrs="asheshkashyapkumar@gmail.com",msg="Hello Ashesh, this is a test email from Python.")
connection.close() 