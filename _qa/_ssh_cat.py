import os
import paramiko

c = paramiko.SSHClient()
c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
c.connect("186.246.11.81", username="root", password=os.environ["SSH_PASS"], timeout=20, allow_agent=False, look_for_keys=False)
stdin, stdout, stderr = c.exec_command("cat /etc/nginx/sites-enabled/portal-timeweb", timeout=20)
print(stdout.read().decode("utf-8", "replace"))
print(stderr.read().decode("utf-8", "replace"))
c.close()
