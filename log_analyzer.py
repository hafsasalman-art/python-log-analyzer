
# Python Log Analyser
# IP Address Analysis

def analyse_ip_addresses():

    # Dictionary to store IP addresses
    ip_attempts = {}

    # Read the log file
    with open("logs/sample.log", "r") as file:

        logs = file.readlines()

    # Analyse each log entry
    for log in logs:

        if "Failed login" in log:

            # Extract IP address
            ip = log.split("from ")[1].strip()

            # Count attempts for each IP
            if ip in ip_attempts:
                ip_attempts[ip] += 1
            else:
                ip_attempts[ip] = 1

    # Display results
    print("\n========== IP ADDRESS ANALYSIS ==========")

    for ip, attempts in ip_attempts.items():

        print("IP Address:", ip)
        print("Failed Attempts:", attempts)

        if attempts >= 3:
            print("WARNING: Possible Brute Force Activity!")

        print("--------------------------------")


analyse_ip_addresses()
