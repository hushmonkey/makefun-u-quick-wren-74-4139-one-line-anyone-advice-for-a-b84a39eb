import os
os.environ["ENTRY_OUT"]="/tmp/test_entry_w1996372.txt"
import importlib.util
spec=importlib.util.spec_from_file_location("m","main.py")
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
m.main()
t=open("/tmp/test_entry_w1996372.txt",encoding="utf-8").read()
print(len(t), repr(t))
assert 1<=len(t)<=120
assert t.strip()
print("OK chars",len(t))
