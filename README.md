# Phishing Email Triage & Python Script

I built this lab in Kali Linux to practice investigating a suspicious email the way a SOC analyst would—first checking the headers manually in the terminal, and then writing a small Python script to speed up the process.

## Why I Did This
When a suspicious email comes in, you should never click links or open attachments normally. Instead, you inspect the raw text of the email (`.eml` file) to figure out where it really came from, safely neutralize ("defang") any bad links, and write down the details for your team. 

After doing it manually, I wrote a quick Python script so I wouldn't have to repeat the same terminal commands every time.

## Tools Used
* **Kali Linux** (Terminal)
* **`grep` & `sed`** (for searching text and replacing characters)
* **Python 3** (using the built-in `re` module to search for patterns)

## What I Found in the Sample Email

### 1. Checking the Headers (`grep`)
I used `grep` to pull out the main sender details from `sample_email.eml` without opening the email in a mail client:
* **Fake Sender:** The `From` address tried to look like Microsoft (`micr0soft-support-verify[.]com`), using a zero `0` instead of the letter `o`.
* **Real Origin:** The `Return-Path` showed the email actually came from `evil-phish-server[.]net` (`185[.]220[.]101[.]45`).
* **Failed Security Checks:** `SPF` failed, `DKIM` was missing, and `DMARC` failed—confirming the sender was spoofed.

![Header Check](1_header_analysis.png)

### 2. Making the Link Safe (`sed`)
Before putting a malicious link into notes or reports, you have to "defang" it so nobody clicks it by accident. I piped `grep` into `sed` to change `http` to `hxxp` and replace dots with `[.]`.

![Defanging URLs](2_defang_iocs.png)

### 3. Automating It with Python (`phish_triage.py`)
To save time, I wrote `phish_triage.py` to read the `.eml` file, check if `SPF` or `DMARC` failed, flag the risk level, and print out the defanged link and IP address automatically.

![Python Script Output](3_python_triage_report.png)

## Files in This Repo
* `sample_email.eml` – The mock phishing email used for testing.
* `phish_triage.py` – The Python script that parses the email and prints the triage report.

## Next Steps / What I'd Add Next
* Connect the script to the VirusTotal API to automatically check if the sender's IP or link has been reported before.
* Export the output directly into a `.txt` report file instead of just printing it in the terminal.
