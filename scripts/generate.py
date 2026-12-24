"""Synthetic corpus. Whole templates go to one split, so variants never leak."""
import csv, random
from pathlib import Path
P = """Account locked|Your account is locked. Verify your password now to restore access
Urgent payment|Your payment failed. Update your card today or service stops
Prize|You won a gift card. Claim your reward before it expires
Parcel fee|Your parcel is held. Pay the small customs fee to release it
Mailbox full|Your mailbox is full. Sign in immediately to keep receiving mail
Tax refund|A tax refund is waiting. Submit your bank details to receive it
Salary update|HR changed the payroll system. Confirm your login to get your salary
Security alert|Unusual sign in detected. Confirm your identity within 24 hours
Invoice|An overdue invoice is attached. Review it now to avoid penalties
CEO request|I am in a meeting and need gift cards urgently. Reply with the codes
Scholarship|You were selected for a scholarship. Enter your student password to accept
Storage|Your cloud storage will be deleted. Verify your account now""".split("\n")
L = """Meeting|The team meeting moved to Sunday. The agenda is in the shared folder
Password reset|You asked to reset your password. Ignore this message if you did not
Order shipped|Your order has shipped and should arrive this week
Lecture|The lecture slides for this week are now on the course page
Lunch|Are you free for lunch after the class tomorrow
Receipt|Thank you for your payment. Your receipt is available in your account
Maintenance|The system will be down for planned maintenance on Friday night
Project|I pushed the changes, can you review the pull request when you can
Grades|Midterm grades were published. Office hours are on Monday
Holiday|The office is closed for the holiday and reopens on Sunday
Newsletter|Here is the monthly newsletter with events and announcements
Sign in notice|A new sign in to your account was recorded. No action needed if it was you""".split("\n")
BAD = ["http://192.0.2.7/login", "http://bit.ly/x9", "http://bank.example.com@evil.test/a",
       "http://secure.login.account.example.test/v", "http://verify-account.test/go"]
GOOD = ["https://portal.example.com/home", "https://example.com/help"]
NAMES = "Sara Omar Lina Yazan Noor Ahmad Rami Dana Zaid Hala Tala Faris Maya Sami Rana Adam Jana Karim".split()

def main():
    rnd = random.Random(7)
    splits = {"train": [], "val": [], "test": []}
    for label, templates in ((1, P), (0, L)):
        order = rnd.sample(range(len(templates)), len(templates))
        for pos, t in enumerate(order):
            split = "train" if pos < 8 else "val" if pos < 10 else "test"
            subject, body = templates[t].split("|")
            for i, name in enumerate(NAMES):
                url = rnd.choice(BAD if label else GOOD)
                reply = "help@other.test" if label and i % 3 == 0 else ""
                splits[split].append(dict(id=f"{label}-{t}-{i}", **{"from": "notice@example.com"},
                    reply_to=reply, return_path="", subject=subject,
                    body=f"Hello {name}, {body}. {url if i % 4 else ''}", label=label, group=f"{label}-{t}"))
    Path("data").mkdir(exist_ok=True)
    for split, rows in splits.items():
        with open(f"data/{split}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, rows[0].keys())
            w.writeheader()
            w.writerows(rows)
        print(split, len(rows))
main()
