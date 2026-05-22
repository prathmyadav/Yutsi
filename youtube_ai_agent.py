import os
import json
import subprocess
from datetime import datetime

# --- CONFIGURATION ---
SEARCH_QUERY = 'How to Make android app with ai'
RECIPIENT_EMAIL = 'umapathiyadav86@gmail.com'
# ---------------------

def search_youtube(query):
    """
    Simulates searching YouTube. 
    In a real environment, you'd use a search API or a tool like 'manus-search'.
    For this code, we assume the AI handles the search via the system tools.
    """
    print(f"Searching YouTube for: {query}...")
    # This is a placeholder for the search logic
    return [
        {"title": "Build Android Apps with Claude Code 2026", "url": "https://youtube.com/watch?v=BMMcmmnjrM8"},
        {"title": "Android Studio AI Game Changer", "url": "https://youtube.com/watch?v=7D-CgTXBFV4"},
        {"title": "Build Your First App in 20 Mins", "url": "https://youtube.com/watch?v=sneNR5KnRJU"}
    ]

def send_email(recipient, subject, body):
    """
    Sends an email using the Gmail MCP tool.
    """
    mcp_input = {
        "messages": [
            {
                "to": [recipient],
                "subject": subject,
                "content": body
            }
        ]
    }
    
    cmd = [
        "manus-mcp-cli", "tool", "call", "gmail_send_messages",
        "--server", "gmail",
        "--input", json.dumps(mcp_input)
    ]
    
    print(f"Sending email to {recipient}...")
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode == 0:
        print("Email sent successfully!")
    else:
        print(f"Failed to send email: {result.stderr}")

def main():
    # 1. Search
    videos = search_youtube(SEARCH_QUERY)
    
    # 2. Format Body
    body = f"Daily YouTube AI Update - {datetime.now().strftime('%Y-%m-%d')}\n\n"
    for i, video in enumerate(videos, 1):
        body += f"{i}. {video['title']}\nURL: {video['url']}\n\n"
    
    # 3. Send
    send_email(RECIPIENT_EMAIL, "Daily YouTube AI Update", body)

if __name__ == "__main__":
    main()
