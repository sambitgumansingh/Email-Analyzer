import tkinter as tk
from gmail import connect_gmail
import datetime
from analyzer import analyze_emails

window=tk.Tk()
window.title('Email-Analyzer')
window.geometry('600x700')
window.config(bg="#1a1a2e")

heading=tk.Label(window , text='Email-Analyzer' , font=("arial",20,"bold") ,fg="white" , bg="#1a1a2e")
heading.pack(pady=20)

subtitle=tk.Label(window , text='Analyze your Emails and check what is happening......', font=("arial",11) , fg="#888888", bg="#1a1a2e")
subtitle.pack()

day_label=tk.Label(window , text='From How Many Days You Want To Analyze Your Mails ?' , font=('arial',11) ,fg="white", bg='#1a1a2e')
day_label.pack(pady=30)

selected_days=tk.IntVar()
selected_days.set(3)

dropdown=tk.OptionMenu(window , selected_days, 1,2,3,4,5,6,7 )
dropdown.pack(pady=20)


def analyze():
    days=selected_days.get()
    status_label.config(text="Connecting to Gmail...")
    window.update()
    service = connect_gmail()
    status_label.config(text="Connected successfully!")
    window.update()
     
    date = datetime.datetime.now() - datetime.timedelta(days=days)
    query = date.strftime("after:%Y/%m/%d")

    
    max_emails=days*8
    results = service.users().messages().list(userId='me',q=query, maxResults=max_emails).execute()
    messages = results.get('messages', [])
    status_label.config(text=f"found {len(messages)} emails from last {days} days.")
    window.update()
   
  
    email_list = []
    for message in messages:
        msg = service.users().messages().get(userId='me', id=message['id'], format='metadata').execute()
       
        headers = msg['payload']['headers']
        email_data = {}
        for header in headers:
            if header['name'] == 'Subject':
                email_data['subject'] = header['value']
            if header['name'] == 'From':
                email_data['from'] = header['value']
        
        email_list.append(email_data)

    status_label.config(text="Analyzing your emails , Please wait...")
    window.update()
    result = analyze_emails(email_list)
    status_label.config(text=f"Done! Showing results for last {days} days.")
    result_box.config(state="normal")
    result_box.delete("1.0", "end")
    result_box.insert("end", result)
    result_box.config(state="disabled")
    


analyze_btn=tk.Button(window, text='Analyze Emails' , command=analyze,font=("Arial", 12, "bold"), bg="#4f8ef7", fg="white", padx=20, pady=8, border=0, cursor="hand2")
analyze_btn.pack()
    
status_label = tk.Label(window, text="", font=("Arial", 10), fg="#4f8ef7", bg="#1a1a2e")
status_label.pack(pady=5)

result_box = tk.Text(window, font=("Arial", 10), bg="#16213e", fg="white", padx=10, pady=10, wrap="word", state="disabled")
result_box.pack(pady=10, padx=20, fill="both", expand=True)

window.mainloop()