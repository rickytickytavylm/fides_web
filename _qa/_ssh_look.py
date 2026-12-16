import os
import paramiko

c = paramiko.SSHClient()
c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
c.connect("186.246.11.81", username="root", password=os.environ["SSH_PASS"], timeout=20, allow_agent=False, look_for_keys=False)
cmd = r"""
echo '--- fides-proxy ---'
cat /etc/nginx/sites-available/fides-proxy
echo '--- certbot ---'
command -v certbot || true
ls /etc/letsencrypt/live 2>/dev/null || true
"""
stdin, stdout, stderr = c.exec_command(cmd, timeout=30)
print(stdout.read().decode("utf-8", "replace"))
err = stderr.read().decode("utf-8", "replace")
if err.strip():
    print("ERR", err[-1500:])
c.close()
