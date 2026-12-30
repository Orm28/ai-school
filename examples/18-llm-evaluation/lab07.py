for attempt in range(3):
    transient=attempt<1
    if not transient:
        print("success",attempt+1);break
    print("retry later")
