from team import supervisor
def bad(w):w.draft="wrong";return w
print(supervisor("hours",max_rounds=2,writer_fn=bad))
