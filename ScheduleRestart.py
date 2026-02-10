
# import os
# import platform
# import subprocess
# import time

# def restart_computer():
#     system_name = platform.system().lower()
#     print(f"Detected operating system: {platform.system()}")

#     if system_name == 'windows':
#         # For Windows: shutdown /r for restart, /t 0 for immediate
#         subprocess.call(["shutdown", "/r", "/t", "0"])
#     elif system_name == 'darwin' or system_name == 'linux':
#         # For macOS/Linux: 'sudo reboot' is common. Script must be run with sudo
#         subprocess.call(["sudo", "reboot"])
#     else:
#         print(f"Unsupported operating system: {system_name}")

# if __name__ == "__main__":
#     confirm = input("Are you sure you want to restart your computer? (yes/no): ")
#     if confirm.lower() == 'yes':
#         print("Initiating computer restart...")
#         time.sleep(1) # Small delay for the message to be seen
#         restart_computer()
#     else:
#         print("Restart cancelled.")


import schedule
import time
import os
import platform
import subprocess

def restart_computer():
    system_name = platform.system().lower()
    print(f"Detected operating system: {platform.system()}")

    if system_name == 'windows':
        # For Windows: shutdown /r for restart, /t 0 for immediate
        subprocess.call(["shutdown", "/r", "/t", "0"])
    elif system_name == 'darwin' or system_name == 'linux':
        # For macOS/Linux: 'sudo reboot' is common. Script must be run with sudo
        subprocess.call(["sudo", "reboot"])
    else:
        print(f"Unsupported operating system: {system_name}")

# Schedule the restart for a specific time, e.g., 2:00 AM
# The format is HH:MM
schedule.every().day.at("14:50").do(restart_computer)

print("Scheduler started. Waiting for the scheduled restart time...")

# Keep the script running
while True:
    schedule.run_pending()
    time.sleep(1)
