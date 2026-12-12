# 3. Contact cleanup and duplicate detection
# Given a list of email addresses:
# - Remove surrounding spaces and normalize case. -->strip() and lower()
# - Remove duplicates while preserving their first appearance.
# - Report each repeated address and its count.-->use dictionary so that key=email and value=count
# - Group the cleaned addresses by domain.-->create another dictionary where key=domain and value=list of emails--> use split function
# Example: " Ana@example.com " and "ana@example.com" represent the same contact.


emails = [
    " Ana@example.com ",
    "john@gmail.com",
    "ana@example.com",
    " Peter@yahoo.com ",
    "JOHN@gmail.com",
    "sam@example.com",
    "peter@yahoo.com",
    "alex@gmail.com"
]

# Step 1: Clean email addresses
cleaned_emails = []

for email in emails:
    email = email.strip().lower()
    cleaned_emails.append(email)


# Step 2: Count email occurrences
email_count = {}

for email in cleaned_emails:
    if email in email_count:
        email_count[email] += 1
    else:
        email_count[email] = 1


# Step 3: Remove duplicates while preserving order
unique_emails = []

for email in cleaned_emails:
    if email not in unique_emails:
        unique_emails.append(email)


# Step 4: Find repeated emails
print("Repeated Email Addresses:")

for email, count in email_count.items():
    if count > 1:
        print(f"{email}: {count} times")


# Step 5: Group emails by domain
domain_groups = {}

for email in unique_emails:
    domain = email.split('@')[1]

    if domain in domain_groups:
        domain_groups[domain].append(email)
    else:
        domain_groups[domain] = [email]


# Display results
print("\nUnique Email Addresses:")
print(unique_emails)

print("\nEmails Grouped By Domain:")

for domain, addresses in domain_groups.items():
    print(f"{domain}: {addresses}")
