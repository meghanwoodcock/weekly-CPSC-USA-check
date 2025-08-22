#!/usr/bin/env python3
import os, re, sys
import requests

URL = "https://www.cpsc.gov/Recalls?tabset=on&search_combined_fields=faire&field_rc_date_value=&field_rc_date_value_1=&field_rc_hazards_target_id=All&field_rc_recall_by_product_target_id=All&field_rc_manufactured_in_value=&field_rc_date_value=&field_rc_date_value_1=&field_rc_hazards_target_id=All&field_rc_recall_by_product_target_id=All"      # <-- put your page URL here
SEARCH_RE = re.compile(r"\bfaire\b", re.IGNORECASE)
USER_AGENT = "WeeklyChecker/1.0 (+https://github.com/)"

def notify(msg: str):
    print(msg)
    webhook = os.getenv("SLACK_WEBHOOK", "")
    if webhook:
        try:
            requests.post(webhook, json={"text": msg}, timeout=10)
        except Exception as e:
            print(f"[warn] Slack notify failed: {e}", file=sys.stderr)

def main():
    r = requests.get(URL, headers={"User-Agent": USER_AGENT}, timeout=20)
    r.raise_for_status()
    html = r.text
    count = len(SEARCH_RE.findall(html))
    found = count > 0
    status = "FOUND ✅" if found else "not found"
    notify(f"Weekly check for 'faire' on {URL}: {status} (matches: {count}).")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        notify(f"❌ Weekly check failed for {URL}: {e}")
        sys.exit(1)
