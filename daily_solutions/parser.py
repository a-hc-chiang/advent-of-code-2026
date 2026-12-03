def read_text_file(file_name):
  with open(file_name, 'r') as file:
      return file.read().splitlines()

def read_numeric_text_file(file_name):
  with open(file_name, 'r') as file:
      return [int(line.strip()) for line in file]
