import os
import requests
import sys
from dotenv import load_dotenv

def main():
  if len(sys.argv) != 2:
    print("Command line is missing")
    sys.exit()

  try:
    n = float(sys.argv[1])

  except ValueError:
    sys.exit(f"{sys.argv[1]} is not a number")

  load_dotenv()
  api_key = os.environ.get("COINCAP_KEY")
  try:
    response = requests.get(
        f"https://rest.coincap.io/v3/assets/bitcoin?apiKey={api_key}",
        timeout=10
    )
    response.raise_for_status()

  except requests.RequestException:
    sys.exit("Could not reach your API")

  price = float(response.json()["data"]["priceUsd"])

  print(f"${n * price:,.4f}")


if __name__ == "__main__":
  main()