#!/usr/bin/env python3
# Close put.gd's ends of the CDP pipe without Browser.close (a worker that died) and time the browser's exit.
import json, os, select, sys, time, subprocess
argv = sys.argv[1:]
r_to, w_to = os.pipe(); r_from, w_from = os.pipe()
pid = os.fork()
if pid == 0:
    try:
        os.setpgid(0, 0)
        os.dup2(r_to, 20); os.dup2(w_from, 21); os.dup2(20, 3); os.dup2(21, 4); os.close(20); os.close(21)
        dn = os.open('/dev/null', os.O_RDWR); os.dup2(dn, 0); os.dup2(dn, 1); os.dup2(dn, 2)
        os.execvp(argv[0], argv)
    finally:
        os._exit(127)
os.close(r_to); os.close(w_from)
os.write(w_to, json.dumps({"id": 1, "method": "Target.createTarget", "params": {"url": "https://example.com/"}}).encode() + b"\0")
select.select([r_from], [], [], 30); time.sleep(4)
tag = os.environ["TAG"]
count = lambda: sum(1 for l in subprocess.run(["ps", "-u", str(os.getuid()), "-o", "args="], capture_output=True, text=True).stdout.splitlines() if tag in l and "pipeeof.py" not in l)
print("before:", count())
t = time.time(); os.close(w_to); os.close(r_from)
while time.time() - t < 20:
    if os.waitpid(pid, os.WNOHANG)[0]: print("first process exited %.2fs after the pipe closed" % (time.time() - t)); break
    time.sleep(0.05)
else:
    print("still running after 20 s")
time.sleep(3); print("left with the profile in args:", count())
zy = sum(1 for l in subprocess.run(["ps", "-u", str(os.getuid()), "-o", "args="], capture_output=True, text=True).stdout.splitlines() if l.startswith("/usr/bin/bwrap") and "type=zygote" in l)
print("portal zygote sandboxes:", zy)
