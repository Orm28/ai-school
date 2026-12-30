from guard import safe_run
print(safe_run([("read_hours",{})]*4,budget=2))
