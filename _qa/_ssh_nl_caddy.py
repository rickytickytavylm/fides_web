import os
import paramiko

c = paramiko.SSHClient()
c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
c.connect("72.56.99.181", username="root", password=os.environ["SSH_PASS"], timeout=25, allow_agent=False, look_for_keys=False)
cmd = r"""
echo '--- caddyfile ---'
wc -l /etc/caddy/Caddyfile
echo '===== FILE ====='
cat /etc/caddy/Caddyfile
echo '===== END ====='
echo '--- caddy version ---'
caddy version
"""
stdin, stdout, stderr = c.exec_command(cmd, timeout=20)
print(stdout.read().decode("utf-8", "replace"))
err = stderr.read().decode("utf-8", "replace")
if err.strip():
    print('ERR', err[-1500:])
c.close()
