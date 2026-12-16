import os
import paramiko

c = paramiko.SSHClient()
c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
c.connect(
    "72.56.99.181",
    username="root",
    password=os.environ["SSH_PASS"],
    timeout=25,
    allow_agent=False,
    look_for_keys=False,
)
cmd = r"""
set +e
echo '--- os ---'
. /etc/os-release 2>/dev/null; echo "$PRETTY_NAME"
echo '--- nginx ---'
nginx -v 2>&1
echo '--- sites ---'
ls -1 /etc/nginx/sites-enabled 2>/dev/null
echo '--- listen ---'
ss -lnt | awk 'NR==1 || /:80|:443|:22/'
echo '--- certbot ---'
command -v certbot && certbot --version
echo '--- curl timeweb ---'
curl -sS -m 20 -o /tmp/tw.health -w 'timeweb_http %{http_code} time %{time_total}\n' https://rickytickytavylm-fides-at-ratio-server-d4c9.twc1.net/health
head -c 240 /tmp/tw.health; echo
"""
stdin, stdout, stderr = c.exec_command(cmd, timeout=40)
print(stdout.read().decode("utf-8", "replace"))
err = stderr.read().decode("utf-8", "replace")
if err.strip():
    print(err[-2000:])
c.close()
