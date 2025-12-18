# Application Health Checker

## Objective
This script checks the health of an application by sending an HTTP request and verifying the status code. It determines if the application is UP or DOWN and handles any errors or timeouts.

## How to Run
1. Ensure you have Python installed.
2. Install the `requests` library using `pip install requests`.
3. Run the script: `python app_health_checker.py`.

## Output
The script will print whether the application is UP or DOWN based on the HTTP status code.

## Example
If the application returns a status code of 200, it will print "Application Status: UP". Otherwise, it will print "Application Status: DOWN".
