import time

# Configuration constants
VALID_USERNAME = "admin"
VALID_PASSWORD = "SecurePassword@123"
MAX_ATTEMPTS = 3
LOCKOUT_DURATION = 30  # Lockout time in seconds

def login_system():
    failed_attempts = 0
    lockout_until = 0

    print("--- Login Attempt Control System ---")
    print(f"(Demo Credentials -> Username: {VALID_USERNAME} | Password: {VALID_PASSWORD})\n")

    while True:
        current_time = time.time()

        # Check if the account is currently locked
        if current_time < lockout_until:
            remaining = int(lockout_until - current_time)
            print(f"[LOCKED] Too many failed attempts. Please wait {remaining} seconds before trying again.")
            time.sleep(min(5, remaining))  # Pause briefly before re-checking
            continue

        # Reset failed attempts once the lockout period has expired
        if lockout_until != 0 and current_time >= lockout_until:
            print("\n[INFO] Temporary lockout expired. You may try logging in again.")
            failed_attempts = 0
            lockout_until = 0

        username = input("Enter Username: ").strip()
        password = input("Enter Password: ").strip()

        if username == VALID_USERNAME and password == VALID_PASSWORD:
            print(f"\n[SUCCESS] Access granted! Welcome, {username}.")
            break
        else:
            failed_attempts += 1
            attempts_left = MAX_ATTEMPTS - failed_attempts

            if attempts_left > 0:
                print(f"[FAILED] Invalid username or password. {attempts_left} attempt(s) remaining.\n")
            else:
                lockout_until = time.time() + LOCKOUT_DURATION
                print(f"\n[ALERT] Maximum failed attempts ({MAX_ATTEMPTS}) reached!")
                print(f"Account temporarily restricted for {LOCKOUT_DURATION} seconds.\n")

if __name__ == "__main__":
    login_system()
