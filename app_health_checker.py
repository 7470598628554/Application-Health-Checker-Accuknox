import requests

def check_application_health(url):
    try:
        response = requests.get(url, timeout=5)

        if response.status_code == 200:
            print("Application Status: UP ✅")
            print(f"HTTP Status Code: {response.status_code}")
        else:
            print("Application Status: DOWN ❌")
            print(f"HTTP Status Code: {response.status_code}")

    except requests.exceptions.RequestException as error:
        print("Application Status: DOWN ❌")
        print("Reason: Application not responding")
        print(f"Error: {error}")

if __name__ == "__main__":
    application_url = "https://opensource-demo.orangehrmlive.com"
    check_application_health(application_url)
