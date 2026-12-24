"""Python programs from 'IS LAB MANUAL SZ.pdf' (Information Security labs 1-13).

Run the file for a menu, or pass a lab number on the command line:
    python is_lab_programs.py 5
    python is_lab_programs.py all
"""

import hashlib
import socket
import sys


def lab_01_introduction_to_information_security() -> None:
    print('Information Security protects data from unauthorized access.')


def lab_02_security_threats_and_vulnerabilities() -> None:
    threats = ['Virus', 'Phishing', 'Malware']
    for t in threats:
        print(t)


def lab_03_password_security_and_authentication(password: str | None = None) -> None:
    if password is None:
        password = input('Enter Password: ')
    if len(password) >= 8:
        print('Strong Password')
    else:
        print('Weak Password')


def lab_04_cryptography_basics() -> None:
    message = 'HELLO'
    print('Encrypted Message:', message[::-1])


def lab_05_caesar_cipher(text: str = 'HELLO', shift: int = 3) -> None:
    cipher = ''
    for ch in text:
        cipher += chr((ord(ch) - 65 + shift) % 26 + 65)
    print(cipher)


def lab_06_playfair_cipher() -> None:
    # Simplified PlayFair example
    print('PlayFair Cipher Demonstration')


def lab_07_network_security_basics() -> None:
    print(socket.gethostname())


def lab_08_firewalls() -> None:
    print('Firewall filters incoming and outgoing traffic.')


def lab_09_antivirus_and_malware() -> None:
    files = ['safe.exe', 'virus.exe']
    for f in files:
        if 'virus' in f:
            print(f, 'Detected as Malware')


def lab_10_email_security_and_phishing() -> None:
    email = 'example@fake.com'
    if 'fake' in email:
        print('Suspicious Email')


def lab_11_digital_signatures() -> None:
    msg = 'Hello'
    print(hashlib.sha256(msg.encode()).hexdigest())


def lab_12_steganography() -> None:
    secret = 'Hidden Message'
    print('Data hidden successfully')


def lab_13_risk_assessment_and_security_policies() -> None:
    risks = ['Low', 'Medium', 'High']
    for r in risks:
        print('Risk Level:', r)


LABS = [
    (1, 'Introduction to Information Security', lab_01_introduction_to_information_security),
    (2, 'Security Threats and Vulnerabilities', lab_02_security_threats_and_vulnerabilities),
    (3, 'Password Security and Authentication', lab_03_password_security_and_authentication),
    (4, 'Cryptography Basics', lab_04_cryptography_basics),
    (5, 'Caesar Cipher', lab_05_caesar_cipher),
    (6, 'Play Fair Cipher', lab_06_playfair_cipher),
    (7, 'Network Security Basics', lab_07_network_security_basics),
    (8, 'Firewalls', lab_08_firewalls),
    (9, 'Antivirus and Malware', lab_09_antivirus_and_malware),
    (10, 'Email Security & Phishing', lab_10_email_security_and_phishing),
    (11, 'Digital Signatures', lab_11_digital_signatures),
    (12, 'Steganography', lab_12_steganography),
    (13, 'Risk Assessment & Security Policies', lab_13_risk_assessment_and_security_policies),
]


def run_lab(number: int, title: str, func, interactive: bool = True) -> None:
    print(f'\n--- Lab {number}: {title} ---')
    if number == 3 and not interactive:
        func('SamplePass123')  # avoid blocking when running all labs
    else:
        func()


def find_lab(choice: str):
    for entry in LABS:
        if str(entry[0]) == choice or entry[1].lower() == choice:
            return entry
    return None


def main() -> None:
    if len(sys.argv) > 1:
        choice = sys.argv[1].strip().lower()
        if choice in ('a', 'all'):
            for entry in LABS:
                run_lab(*entry, interactive=False)
            return
        entry = find_lab(choice)
        if entry is None:
            print('Unknown lab. Choose 1-13 or "all".')
            return
        run_lab(*entry)
        return

    print('Information Security Lab Programs')
    for number, title, _ in LABS:
        print(f' {number:2}. {title}')
    print('  a. Run all labs')
    print('  q. Quit')

    while True:
        choice = input('\nSelect a lab: ').strip().lower()
        if choice in ('q', 'quit', 'exit'):
            break
        if choice in ('a', 'all'):
            for entry in LABS:
                run_lab(*entry, interactive=False)
            continue
        entry = find_lab(choice)
        if entry is None:
            print('Invalid choice. Enter 1-13, "all", or "q".')
            continue
        run_lab(*entry)


if __name__ == '__main__':
    main()
