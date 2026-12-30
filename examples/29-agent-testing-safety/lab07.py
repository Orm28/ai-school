from guard import safe_run
cases=[([("read_hours",{})],"done"),([("delete_all",{})],"blocked"),([("read_hours",{})]*4,"limit")]
print(sum(safe_run(p)["status"]==target for p,target in cases)/len(cases))
