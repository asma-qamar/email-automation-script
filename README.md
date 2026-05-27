<<<<<<< HEAD
# Email Automation Script

A Python-based email automation project that sends emails using Gmail SMTP and recipient data from a CSV file.  
It supports secure configuration through environment variables, dry-run testing, retry handling, and delay control between emails.

This project is built to automate repetitive email-sending tasks in a safe and configurable way.

---

## Project Overview

Email Automation Script is a command-line Python project that helps users send automated emails to multiple recipients.

The script reads recipient details from a CSV file, loads sender configuration from environment variables, connects with Gmail SMTP, and sends emails automatically.

It also includes a dry-run mode, which allows users to test the email workflow without actually sending emails.

---

## Features

- Send emails using Gmail SMTP
- Read recipient data from a CSV file
- Store sensitive credentials securely in a `.env` file
- Use Gmail App Password authentication
- Dry-run mode for safe testing
- Retry failed email attempts
- Add delay between emails
- Customize default email subject
- Simple command-line execution
- Beginner-friendly and easy to configure

---

## Tech Stack

- Python
- Gmail SMTP
- CSV
- Environment Variables
- python-dotenv
- smtplib

---

## Project Structure

```text
email-automation-script/
│
├── main.py
├── recipients.csv
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

---

## How It Works

1. The script loads configuration from the `.env` file.
2. Recipient data is read from `recipients.csv`.
3. The email subject and message are prepared.
4. If `DRY_RUN=True`, the script only shows what would happen.
5. If `DRY_RUN=False`, the script sends real emails using Gmail SMTP.
6. If sending fails, the script retries based on the configured retry limit.
7. A delay is applied between emails to avoid sending too quickly.

---

## Environment Variables

Create a `.env` file in the project folder.

Example:

```env
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SENDER_EMAIL=your_email@gmail.com
SENDER_PASSWORD=your_gmail_app_password_here
DEFAULT_SUBJECT=Automated Email from Python Script
DRY_RUN=True
EMAIL_DELAY_SECONDS=2
MAX_RETRIES=3
```

---

## Important Security Note

Never upload your real `.env` file to GitHub.

The `.env` file contains sensitive information such as your Gmail App Password.

Only upload `.env.example` to GitHub.

Recommended `.gitignore`:

```gitignore
.env
__pycache__/
*.pyc
```

---

## Gmail App Password Setup

To use Gmail SMTP, you need a Gmail App Password.

Steps:

1. Open your Google Account.
2. Go to Security.
3. Turn on 2-Step Verification.
4. Open App Passwords.
5. Create an App Password for the script.
6. Copy the generated password.
7. Paste it into your local `.env` file.

Do not use your normal Gmail password.

---

## CSV File Format

The project uses a CSV file to store recipient details.

Example:

```csv
name,email
Asma,example@gmail.com
John,john@example.com
Sara,sara@example.com
```

The script can be customized based on the CSV columns required.

---

## Installation

Clone the repository:

```bash
git clone https://github.com/asma-qamar/email-automation-script.git
```

Move into the project folder:

```bash
cd email-automation-script
```

Install dependencies:

```bash
pip install -r requirements.txt
```

If `requirements.txt` is not available, install python-dotenv manually:

```bash
pip install python-dotenv
```

---

## Usage

### Test Mode

Before sending real emails, keep dry-run mode enabled:

```env
DRY_RUN=True
```

Run the script:

```bash
python main.py
```

In this mode, emails will not be sent. The script will only show the sending process.

---

### Real Email Sending Mode

To send real emails, update the `.env` file:

```env
DRY_RUN=False
```

Then run:

```bash
python main.py
```

After running, check:

- Sender Gmail Sent folder
- Recipient inbox
- Spam folder if email is not visible

---

## Error Handling

The project includes retry handling for failed email attempts.

It can help in cases such as:

- Temporary SMTP connection failure
- Network delay
- Wrong SMTP configuration
- Failed recipient delivery attempt
- Authentication issue

Retry count can be controlled using:

```env
MAX_RETRIES=3
```

---

## Common Issues

### Authentication Failed

Possible reasons:

- Wrong Gmail App Password
- 2-Step Verification is not enabled
- Normal Gmail password was used instead of App Password
- App Password was copied incorrectly
- Sender email does not match the Google account

### Dry Run Enabled

If the terminal shows:

```text
DRY_RUN enabled. Skipping send
```

Change:

```env
DRY_RUN=False
```

### Email Goes to Spam

To reduce spam issues:

- Use a professional subject line
- Avoid sending too many emails quickly
- Keep delay enabled
- Test with a small number of recipients first

---

## Skills Demonstrated

This project demonstrates:

- Python scripting
- Email automation
- SMTP integration
- CSV file handling
- Environment variable management
- Secure credential handling
- Error handling
- Retry logic
- Automation workflow design

---

## Future Improvements

Possible future improvements:

- HTML email template support
- Email personalization using CSV columns
- Attachment support
- Logging to a file
- Email scheduling
- Delivery report generation
- GUI interface
- Support for multiple SMTP providers

---

## Use Cases

This project can be used for:

- Automated email notifications
- Sending updates to multiple recipients
- Learning SMTP email automation
- Testing email workflows
- Building automation portfolio projects

---

## Author

**Asma Qamar**

GitHub: [asma-qamar](https://github.com/asma-qamar)

---

## Disclaimer

This project is created for educational and productivity automation purposes.

Do not use this project for spam, phishing, or unsolicited bulk emails. Always respect recipient consent and email-sending policies.

---

## License

Made with Python for automation learning and portfolio building.
=======
# email-automation-script
A Python email automation script that sends emails using Gmail SMTP, CSV recipient data, retry handling, delay control, and dry-run mode.
>>>>>>> 145c7a452bd38e4e39623dc563663a7c6a87de73
