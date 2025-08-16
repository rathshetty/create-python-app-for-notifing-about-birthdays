import json
import smtplib
from email.mime.text import MIMEText
from datetime import datetime

# Load configuration
with open('config.json') as config_file:
    config = json.load(config_file)

# Load birthdays
with open('birthdays.json') as birthdays_file:
    birthdays = json.load(birthdays_file)

# Function to send email
def send_email(subject, body, to_email):
    try:
        msg = MIMEText(body)
        msg['Subject'] = subject
        msg['From'] = config['email']['from_email']
        msg['To'] = to_email

        with smtplib.SMTP(config['email']['smtp_server'], config['email']['smtp_port']) as server:
            server.starttls()
            server.login(config['email']['from_email'], config['email']['password'])
            server.sendmail(config['email']['from_email'], to_email, msg.as_string())
        print(f"Email sent to {to_email}")
    except Exception as e:
        print(f"Failed to send email: {e}")

# Function to check today's birthdays
def check_birthdays():
    today = datetime.now().strftime('%m-%d')
    for person in birthdays:
        if person['date'] == today:
            send_email(
                subject=f"Happy Birthday {person['name']}!",
                body=f"Dear {person['name']},\n\nWishing you a very happy birthday!\n\nBest wishes,\nYour Team",
                to_email=person['email']
            )

if __name__ == '__main__':
    check_birthdays()