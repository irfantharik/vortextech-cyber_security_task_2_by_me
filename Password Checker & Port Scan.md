# vortextech-cyber_security_task_2_by_me
vortextech task are here

# Week 2 Write-Up — Password Checker & Port Scan

**Name:** Irfan Tharik P
**Track:** Cyber Security Internship
**Program:** Vortex Tech, Week 2 of 4

## Part 1: Password Strength Checker

### Logic
The script (`password_checker.py`) evaluates a password against five criteria: minimum length of 8 characters, presence of an uppercase letter, a lowercase letter, a digit, and a special character. It also checks the password against a small list of extremely common passwords (e.g. `123456`, `password`, `qwerty`) and immediately flags a match as Weak regardless of the other criteria. Based on how many of the five checks pass, the password is rated Weak (0-2 checks), Medium (3-4 checks), or Strong (all 5), and specific feedback is printed for whichever checks failed.

### Example Output

| Password | Rating | Feedback |
|---|---|---|
| `123456` | Weak | Common password — choose something unique |
| `password` | Weak | Common password — choose something unique |
| `salman123` | Medium | Add an uppercase letter; add a special character |
| `Salman123` | Medium | Add a special character |
| `Salman123!` | Strong | No changes needed |
| `K9$mP2#vQx7z` | Strong | No changes needed |

These results match expectations: passwords from the common-password list are always flagged Weak no matter what, while genuine strength scales with length and character variety.

## Part 2: Port Scanning

### Commands used
```
nmap localhost
```
or, to scan the full local subnet (only my own home network):
```
nmap 192.168.1.0/24
```

### Scan Results

*(Fill in with your actual output after running Nmap — replace the example row below with what you see on your machine.)*

| Port | State | Likely Service |
|---|---|---|
| 22 | open | SSH — remote login |
| 80 | open | HTTP — web server |
| 443 | open | HTTPS — encrypted web server |
| 445 | open | SMB — Windows file sharing |
| 3389 | open | RDP — Windows Remote Desktop |

Common port-to-service mappings for reference: 21 = FTP, 22 = SSH, 23 = Telnet, 25 = SMTP, 53 = DNS, 80 = HTTP, 110 = POP3, 143 = IMAP, 443 = HTTPS, 445 = SMB, 3306 = MySQL, 3389 = RDP.

## Reflection

A weak password and an open port are really two sides of the same problem: both are unguarded entry points into a system. A password like `123456` gives an attacker a way in with zero effort, since automated tools try lists of common passwords in seconds. An open port on a service that doesn't need to be exposed — for example, RDP left open to the internet — gives an attacker a direct path to attempt exactly that kind of attack. In a real environment, both weaknesses compound each other: an open, unnecessary service combined with weak or default credentials is one of the most common ways systems actually get breached. This exercise made clear that basic hygiene — strong unique passwords and closing ports you don't need — removes a huge share of the easiest attack paths, even before any advanced defenses come into play.
