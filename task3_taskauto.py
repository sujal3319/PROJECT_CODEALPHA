import os
import webbrowser
import schedule
import time
from datetime import datetime

# ==== TASK FUNCTIONS ====

def open_website():
    url = input("Enter website URL to open: ")
    print(f"Opening {url} in your browser...")
    webbrowser.open(url)

def run_script():
    script_name = input("Enter the Python script filename (e.g., my_script.py): ")
    if os.path.isfile(script_name):
        print(f"Running script {script_name}...")
        os.system(f"python {script_name}")
    else:
        print("Script not found!")

def rename_files():
    folder = input("Enter folder path containing files to rename: ")
    prefix = input("Enter new filename prefix: ")

    try:
        files = os.listdir(folder)
        for idx, file in enumerate(files):
            ext = os.path.splitext(file)[1]
            new_name = f"{prefix}_{idx+1}{ext}"
            os.rename(os.path.join(folder, file), os.path.join(folder, new_name))
        print("Files renamed successfully.")
    except Exception as e:
        print(f"Error: {e}")

def organize_folder():
    folder = input("Enter folder path to organize: ")
    try:
        for file in os.listdir(folder):
            filepath = os.path.join(folder, file)
            if os.path.isfile(filepath):
                ext = os.path.splitext(file)[1][1:]
                target_folder = os.path.join(folder, ext.upper())
                os.makedirs(target_folder, exist_ok=True)
                os.rename(filepath, os.path.join(target_folder, file))
        print("Folder organized by file type.")
    except Exception as e:
        print(f"Error: {e}")

def send_email():
    import smtplib
    from email.message import EmailMessage

    sender = input("Your Gmail address: ")
    app_password = input("App password (not your Gmail password): ")
    to = input("Recipient: ")
    subject = input("Subject: ")
    body = input("Message: ")

    msg = EmailMessage()
    msg.set_content(body)
    msg['Subject'] = subject
    msg['From'] = sender
    msg['To'] = to

    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(sender, app_password)
            smtp.send_message(msg)
        print("Email sent successfully.")
    except Exception as e:
        print(f"Error: {e}")

# ==== TASK SCHEDULING ====

def schedule_task():
    print("\nSchedule Task Options:")
    print("1. Open Website")
    print("2. Run Script")
    task_choice = input("Choose a task to schedule: ")

    time_input = input("Enter time to run task (HH:MM 24-hour format): ")

    if task_choice == '1':
        schedule.every().day.at(time_input).do(open_website)
    elif task_choice == '2':
        schedule.every().day.at(time_input).do(run_script)
    else:
        print("Invalid choice.")

    print("Task scheduled. Waiting... Press Ctrl+C to stop.")

    while True:
        schedule.run_pending()
        time.sleep(1)

# ==== MAIN MENU ====

def main():
    while True:
        print("\n=== 🛠️ Task Automation Menu ===")
        print("1. Open Website")
        print("2. Run Python Script")
        print("3. Rename Files in Folder")
        print("4. Organize Folder by File Type")
        print("5. Send Email (Gmail)")
        print("6. Schedule a Task")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            open_website()
        elif choice == '2':
            run_script()
        elif choice == '3':
            rename_files()
        elif choice == '4':
            organize_folder()
        elif choice == '5':
            send_email()
        elif choice == '6':
            schedule_task()
        elif choice == '7':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
