def main():
  file = input("File name: ")
  file = file.strip().lower()
  print(check_extension(file))

def check_extension(file_name):

  if (file_name.endswith(".jpg") or file_name.endswith(".jpeg") or file_name.endswith(".gif") or file_name.endswith(".png")):
      return "image/jpeg"
  elif(file_name.endswith(".pdf")):
    return "pdf"
  elif(file_name.endswith(".txt")):
    return "text"
  elif(file_name.endswith(".zip")):
    return "zip"
  else:
    return "application/octet-stream"

main()