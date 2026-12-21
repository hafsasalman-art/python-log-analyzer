# ==================================
#       PYTHON LOG ANALYSER
# ==================================

print("Welcome to Python Log Analyser")

# Reading the log file

file = open("logs/sample.log", "r")

# Displaying the log file

data = file.read()

print(data)

# Closing the file

file.close()

print("Log file reading completed!")