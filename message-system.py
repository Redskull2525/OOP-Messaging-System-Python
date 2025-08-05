from datetime import datetime

class User:
    def __init__(self, username):
        self.username = username
        self.inbox = []
        self.blocked_users = []

    def block_user(self, user):
        self.blocked_users.append(user.username)
        print(f"{self.username} blocked {user.username}.")

    def unblock_user(self, user):
        if user.username in self.blocked_users:
            self.blocked_users.remove(user.username)
            print(f"{self.username} unblocked {user.username}.")
        else:
            print(f"{user.username} is not blocked.")

    def send_message(self, recipient, content):
        if self.username in recipient.blocked_users:
            print(f"Message failed: {recipient.username} has blocked you.")
            return

        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        message = {
            'from': self.username,
            'content': content,
            'timestamp': timestamp
        }
        recipient.receive_message(message)
        print(f"Message sent from {self.username} to {recipient.username}.")

    def receive_message(self, message):
        self.inbox.append(message)

    def show_inbox(self):
        print(f"\n📥 Inbox of {self.username}:")
        if not self.inbox:
            print("  (No messages)")
        for idx, msg in enumerate(self.inbox, 1):
            print(f"  {idx}. [{msg['timestamp']}] {msg['from']} → {msg['content']}")

    def delete_message(self, index):
        if 0 <= index < len(self.inbox):
            deleted = self.inbox.pop(index)
            print(f"Deleted message from {deleted['from']}.")
        else:
            print("Invalid message index.")

# --- Usage Example ---

# Create users
abhishek = User("Abhishek")
anjali = User("Anjali")
raj = User("Raj")

# Messaging
abhishek.send_message(anjali, "Hi Anjali!")
anjali.send_message(abhishek, "Hello Abhishek! What's up?")
raj.send_message(abhishek, "Hey bro!")

# Blocking
abhishek.block_user(raj)
raj.send_message(abhishek, "Why did you block me?")  # This will fail

# Inbox display
abhishek.show_inbox()
anjali.show_inbox()

# Delete a message
abhishek.delete_message(1)  # Delete 2nd message
abhishek.show_inbox()

# Unblock and retry
abhishek.unblock_user(raj)
raj.send_message(abhishek, "Thanks for unblocking me!")
abhishek.show_inbox()
