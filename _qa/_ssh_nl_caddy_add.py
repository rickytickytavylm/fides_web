import os
import paramiko

BLOCK = r"""
portal.72-56-99-181.sslip.io {
	reverse_proxy https://rickytickytavylm-fides-at-ratio-server-d4c9.twc1.net {
		header_up Host rickytickytavylm-fides-at-ratio-server-d4c9.twc1.net
		flush_interval -1
		transport http {
			tls
			tls_server_name rickytickytavylm-fides-at-ratio-server-d4c9.twc1.net
			dial_timeout 20s
			response_header_timeout 120s
		}
	}
}
"""

c = paramiko.SSHClient()
c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
c.connect("72.56.99.181", username="root", password=os.environ["SSH_PASS"], timeout=25, allow_agent=False, look_for_keys=False)
sftp = c.open_sftp()
with sftp.file("/root/portal-timeweb.caddy", "w") as f:
    f.write(BLOCK.strip() + "\n")
sftp.close()
cmd = r"""
set -e
cp -a /etc/caddy/Caddyfile /root/Caddyfile.bak-portal
if ! grep -q 'portal.72-56-99-181.sslip.io' /etc/caddy/Caddyfile; then
  printf '\n' >> /etc/caddy/Caddyfile
  cat /root/portal-timeweb.caddy >> /etc/caddy/Caddyfile
fi
caddy validate --config /etc/caddy/Caddyfile
systemctl reload caddy
echo RELOAD_OK
sleep 2
systemctl is-active caddy
"""
stdin, stdout, stderr = c.exec_command(cmd, timeout=40)
print(stdout.read().decode("utf-8", "replace"))
print(stderr.read().decode("utf-8", "replace")[-2500:])
c.close()
