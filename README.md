# Birthday Notifier

This application sends email notifications for birthdays.

## Setup Instructions

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-directory>
   ```

2. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Configure the application:
   - Update `config.json` with your email settings.
   - Add birthdays to `birthdays.json` in the format `{"name": "Name", "date": "MM-DD", "email": "email@example.com"}`.

4. Run the application:
   ```bash
   python src/main.py
   ```

## Notes
- Ensure that your email provider allows SMTP access and that you have enabled "less secure apps" if necessary.
- The application checks for birthdays based on the current date and sends emails accordingly.