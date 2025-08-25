#Email Batch Sender

def email_sender(emails):
    """Generator to yield emails with pause/resume and failure simulation."""
    total_sent = 0
    batch_size = 1  # default batch size
    i = 0
    while i < len(emails):
        try:
            for _ in range(batch_size):
                if i >= len(emails):
                    break
                email = emails[i]
                i += 1
                total_sent += 1
                # yield email and allow dynamic batch_size control
                batch_size = (yield email) or 1
        except Exception as e:
            print(f"⚠️ Error sending email {email}: {e}")
            batch_size = 1  # reset batch after failure
    return total_sent  # StopIteration.value


# --- Example usage ---
emails = [
    "alice@example.com",
    "bob@example.com",
    "carol@example.com",
    "dave@example.com",
    "eve@example.com"
]

gen = email_sender(emails)

print("Sending emails with dynamic batch size:")
try:
    print(next(gen))                # start generator
    print(gen.send(2))              # send next 2 emails
    print(gen.send(3))              # send next 3 emails
    gen.throw(ValueError("SMTP Error"))  # simulate failure
    print(next(gen))                # resume after failure
except StopIteration as e:
    print(f"\n✅ All emails sent, total count: {e.value}")
