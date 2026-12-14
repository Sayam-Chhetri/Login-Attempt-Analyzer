import csv
import os
os.chdir(r"C:\Users\sayan\OneDrive\Desktop\login_attempt_analyzer")

def login_attempt_analyzer():
    try:
        with open('login_data.csv','r') as f:
            reader=csv.DictReader(f)
            attempts = {}
            threshold = 3
            found_suspicious = False
            for row in reader:
                username = row['username']
                status = row['status']

                if status == "Failed":
                   attempts[username] = attempts.get(username, 0) + 1
               
            print('''LOGIN ANALYSIS REPORT
            ---------------------''')    
            for user, count in attempts.items():
                print(f'Username: {user}, Failed Attempts: {count}')

            print('''SUSPICIOUS ACCOUNTS
    -------------------''')
            for user, count in attempts.items():
                if count>=threshold:
                   print(f"{user} is suspicious with {count} failed attempts.")
                   found_suspicious = True

            if(not found_suspicious):
                   print("No suspicious accounts found.")

    except FileNotFoundError:
           print("Error: The prompted file was not found.")    

        

login_attempt_analyzer()
