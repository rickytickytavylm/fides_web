import os
import paramiko

c = paramiko.SSHClient()
c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
c.connect("72.56.99.181", username="root", password=os.environ["SSH_PASS"], timeout=25, allow_agent=False, look_for_keys=False)
cmd = r"""
echo '--- procs 80/443 ---'
ss -lntp | awk '/:80|:443/'
echo '--- docker ---'
command -v docker && docker ps --format 'table {{.Names}}\t{{.Image}}\t{{.Ports}}\t{{.Status}}'
echo '--- units ---'
systemctl list-units --type=service --state=running --no-pager | awk 'NR==1 || /nginx|caddy|traefik|proxy|haproxy|apache|mtproto|telegram/'
echo '--- bins ---'
command -v caddy; command -v haproxy; command -v apache2; ls /etc/caddy 2>/dev/null | head
echo '--- listeners all ---'
ss -lntp
"""
stdin, stdout, stderr = c.exec_command(cmd, timeout=30)
print(stdout.read().decode("utf-8", "replace"))
err = stderr.read().decode("utf-8", "replace")
if err.strip():
    print('ERR', err[-1500:])
c.close()
