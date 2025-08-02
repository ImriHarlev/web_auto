# Ride Register Automation

This project automates the process of registering for rides using Selenium WebDriver. It interacts with a web portal to log in, select a date, location, and time, and attempts to register for a matching ride. Logging is provided for monitoring and debugging.

## Requirements

- Python 3.x
- Google Chrome browser
- ChromeDriver (automatically managed)
- The following Python packages:
  - selenium
  - webdriver-manager

Install dependencies with:

```sh
pip install selenium webdriver-manager
```

## Usage

Run the script from the command line with the required arguments:

```sh
python ride-register.py -d <registerDate> -l <rideLocation> -p <phone> -t <rideTime>
```

**Arguments:**

- `-d`, `--registerDate` : Date to register for (format: DD/MM/YYYY)
- `-l`, `--rideLocation` : Ride location (string, as appears on the site)
- `-p`, `--phone`        : Phone number for login
- `-t`, `--rideTime`     : Desired ride time (e.g., "13:00")

**Example:**

```sh
python ride-register.py -d 04/12/2023 -l "מעוף - מפקדה" -p 0528191855 -t 13:00
```

## Logging

Logs are written to `logs.txt` in the project directory.

## Notes

- The script will keep trying to register until successful.
- Make sure Chrome is installed and up to date.
- The script interacts with a specific Oracle Cloud web portal for ride registration.

## Disclaimer

This project is for educational and personal automation purposes. Use responsibly and ensure compliance with the website's terms of service.