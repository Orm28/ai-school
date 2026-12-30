def writer():return "Closes at 18:00"
def reviewer(text):return "pass" if "18:00" in text else "review"
print(reviewer(writer()))
