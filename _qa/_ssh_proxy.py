import os
import paramiko

CONF = r"""
server {
    listen 80;
    listen [::]:80;
    server_name portal.186-246-11-81.sslip.io;

    client_max_body_size 40m;

    location / {
        proxy_pass https://rickytickytavylm-fides-at-ratio-server-d4c9.twc1.net;
        proxy_ssl_server_name on;
        proxy_ssl_name rickytickytavylm-fides-at-ratio-server-d4c9.twc1.net;
        proxy_set_header Host rickytickytavylm-fides-at-ratio-server-d4c9.twc1.net;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_http_version 1.1;
        proxy_set_header Connection "";
        proxy_buffering off;
        proxy_cache off;
        proxy_read_timeout 3600s;
        proxy_send_timeout 3600s;
    }
}
"""

c = paramiko.SSHClient()
c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
c.connect("186.246.11.81", username="root", password=os.environ["SSH_PASS"], timeout=20, allow_agent=False, look_for_keys=False)
sftp = c.open_sftp()
with sftp.file("/etc/nginx/sites-available/portal-timeweb", "w") as f:
    f.write(CONF)
sftp.close()
cmd = r"""
set -e
ln -sfn /etc/nginx/sites-available/portal-timeweb /etc/nginx/sites-enabled/portal-timeweb
nginx -t
systemctl reload nginx
certbot --nginx -d portal.186-246-11-81.sslip.io --non-interactive --agree-tos --register-unsafely-without-email --redirect
nginx -t
echo CERT_OK
"""
stdin, stdout, stderr = c.exec_command(cmd, timeout=120)
out = stdout.read().decode("utf-8", "replace")
err = stderr.read().decode("utf-8", "replace")
print(out)
print(err[-3000:])
c.close()
