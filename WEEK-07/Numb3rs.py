import re

def main():
  ip = input("Enter IPv4 address: ")
  print(validate(ip))

def validate(ip):
  octet = r"(?:25[0-5]|2[0-4]\d|1\d{2}|[1-9]\d|\d)"
  ipv4_pattern = re.compile(rf"^{octet}\.{octet}\.{octet}\.{octet}$")
  return bool(ipv4_pattern.fullmatch(ip))
if __name__ == "__main__":
  main()