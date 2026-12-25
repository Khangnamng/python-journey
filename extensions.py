file_name = input("File name: ").strip().lower()
end_file_name = file_name.split(".")[-1]
if file_name.endswith((".gif", ".jpg", ".jpeg", ".png", ".pdf", ".txt", ".zip")):
    print (f'image/{end_file_name}')
else:
    print("application/octet-stream")
    