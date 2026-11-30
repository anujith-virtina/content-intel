"""dashboard_keepalive.py: pings the SEO Task Dashboard so the Render free instance
does not fall asleep (it sleeps after ~15 idle minutes and starts EMPTY on wake).
Meant to run every 10 minutes from a Windows scheduled task.

The task API needs a signed-in browser session ({"error": "Please log in."} from
curl), so this script only keeps the app awake. Refilling rows is done from the
signed-in Chrome tab with scripts/dashboard_rows.py (see .claude/commands/seo-run.md)."""
import os, subprocess, datetime

BASE = 'https://seo-dashboard-e8hw.onrender.com/'
LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'logs', 'dashboard-keepalive.log')

code = subprocess.run(['curl', '-s', '-o', os.devnull, '-w', '%{http_code}', '-m', '90', BASE],
                      capture_output=True, text=True).stdout
os.makedirs(os.path.dirname(LOG), exist_ok=True)
with open(LOG, 'a', encoding='utf-8') as f:
    f.write(f"{datetime.datetime.now():%Y-%m-%d %H:%M} ping {code}\n")
print('ping', code)
