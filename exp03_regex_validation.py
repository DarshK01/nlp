import re

def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.fullmatch(pattern, email) is not None

def validate_mobile(mobile):
    pattern = r'^[6-9]\d{9}$'
    return re.fullmatch(pattern, mobile) is not None

def validate_landline(landline):
    pattern = r'^0\d{2,4}-\d{6,8}$'
    return re.fullmatch(pattern, landline) is not None

email_corpus = [
    "john.doe@example.com", "alice123@gmail.com", "noatsign.com", "user.test99@.co.in",
    "megha@sharma@domain.com", "support@company.org", "ravi.patel@university", "team@project.io",
    "@domain.com", "info@site.c", "valid_email@edu.org", "justtext",
    "admin123@portal.in", "blog.writer@blogsite.com"
]

mobile_corpus = [
    "9876543210", "0123456789", "9123456789", "123456789", "7894561230", "99887766",
    "9090909090", "5678901234", "9812345678", "9600123456", "888888888", "99999999999",
    "abcdefghij", "8899776655", "8877665544", "7766554433"
]

landline_corpus = [
    "022-23456789", "044-22334455", "080-26543", "01145678901", "040-33445566",
    "0755-441122334", "033-2987654", "0731-227788", "0612-3344A211", "0522-45007890",
    "026-4567890", "044-22334", "000-1234567", "041-76543210", "080/23456789", "040--33445566"
]

def group_valid_invalid(data_list, validation_function):
    valid, invalid = [], []
    for item in data_list:
        if validation_function(item):
            valid.append(item)
        else:
            invalid.append(item)
    return valid, invalid

email_valid, email_invalid = group_valid_invalid(email_corpus, validate_email)
mobile_valid, mobile_invalid = group_valid_invalid(mobile_corpus, validate_mobile)
landline_valid, landline_invalid = group_valid_invalid(landline_corpus, validate_landline)

def print_grouped(title, valid_list, invalid_list):
    print(f"\n=== {title} ===")
    print("Valid Entries:")
    for item in valid_list:
        print(" ", item)
    print("Invalid Entries:")
    for item in invalid_list:
        print(" ", item)

print_grouped("Email Validation", email_valid, email_invalid)
print_grouped("Mobile Number Validation", mobile_valid, mobile_invalid)
print_grouped("Landline Number Validation", landline_valid, landline_invalid)
