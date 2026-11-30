import re

url = input("URL of twitter profile: ").strip()

if matches := re.search(r"^https?://(?:www\.)?twitter\.com/([a-z0-9_]+)$", url, re.IGNORECASE):
  print(f"Username:", matches.group(1))