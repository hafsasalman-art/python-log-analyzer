
# =====================================
# PYTHON LOG ANALYSER
# THREAT DETECTION MODULE
# =====================================

def detect_threats():

    # Read log file
    with open("logs/sample.log", "r") as file:
        logs = file.readlines()

    print("\n========== SECURITY ALERTS ==========")

    alert_count = 0

    # Check every log entry
    for log in logs:

        if "Failed login" in log:

            alert_count += 1

            print("[WARNING] Failed Login Attempt Detected")
            print("Details:", log.strip())

        elif "Unauthorized access" in log:

            alert_count += 1

            print("[CRITICAL] Unauthorized Access Attempt!")
            print("Details:", log.strip())

    print("\n========== ALERT SUMMARY ==========")
    print("Total Security Alerts:", alert_count)


# Run threat detection
detect_threats()
