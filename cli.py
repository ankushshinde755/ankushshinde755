#!/usr/bin/env python3
# Created by Ankush Shinde (https://github.com/ankushshinde755)
# Cloud Application Engineer @ Acquia

import sys
import time

CYAN = "\033[38;2;56;189;248m"
PURPLE = "\033[38;2;192;132;252m"
GREEN = "\033[38;2;74;222;128m"
AMBER = "\033[38;2;251;191;36m"
MUTED = "\033[38;2;148;163;184m"
BOLD = "\033[1m"
RESET = "\033[0m"

def typewriter(text, delay=0.008):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def main():
    print(f"\n{CYAN}{BOLD}┌───────────────────────────────────────────────────────────────────┐{RESET}")
    print(f"{CYAN}{BOLD}│  >_ ANKUSH SHINDE • Cloud Application Engineer @ Acquia           │{RESET}")
    print(f"{CYAN}{BOLD}└───────────────────────────────────────────────────────────────────┘{RESET}\n")

    typewriter(f"{PURPLE}{BOLD}=== OPERATIONAL PROFILE ==={RESET}")
    typewriter(f"  {CYAN}• Role:{RESET}  Cloud Application Engineer at {PURPLE}Acquia{RESET}")
    typewriter(f"  {CYAN}• Focus:{RESET} DevOps, SRE, Big Data Observability & Cloud Automation")
    typewriter(f"  {CYAN}• Stack:{RESET} AWS, GCP, Kubernetes, Snowflake, Terraform, Python, Bash\n")

    typewriter(f"{PURPLE}{BOLD}=== FEATURED OPEN-SOURCE PROJECTS ==={RESET}")
    print(f"  {GREEN}★ BassEQ{RESET} {AMBER}[Featured Release]{RESET}
    {MUTED}Open-source audio equalizer utility for low-end bass tuning{RESET}
    {CYAN}→ https://github.com/ankushshinde755/BassEQ{RESET}\n
  {GREEN}★ NextDNS-Portal-Android{RESET} {AMBER}[Featured Release]{RESET}")
    print(f"    {MUTED}Open-source Android portal for managing NextDNS privacy & DNS configs{RESET}")
    print(f"    {CYAN}→ https://github.com/ankushshinde755/NextDNS-Portal-Android{RESET}\n")

    print(f"  {CYAN}• Termux-APK-Manager{RESET}")
    print(f"    {MUTED}Manage, backup & inspect Android APKs inside Termux Linux{RESET}")
    print(f"    {CYAN}→ https://github.com/ankushshinde755/Termux-APK-Manager{RESET}\n")

    print(f"  {CYAN}• The-Gym{RESET}")
    print(f"    {MUTED}Responsive fitness & workout tracking web platform{RESET}")
    print(f"    {CYAN}→ https://github.com/ankushshinde755/The-Gym{RESET}\n")

    typewriter(f"{PURPLE}{BOLD}=== CONNECT & LIVE CONSOLE ==={RESET}")
    print(f"  • {CYAN}Web Console:{RESET} https://ankushshinde755.github.io/ankushshinde755/")
    print(f"  • {CYAN}GitHub:{RESET}      https://github.com/ankushshinde755")
    print(f"  • {CYAN}LinkedIn:{RESET}    https://www.linkedin.com/in/ankush-shinde-58a67a14b/\n")

    print(f"{GREEN}{BOLD}✓ Systems Online • Cybernetic Console v6.5{RESET}\n")

if __name__ == "__main__":
    main()
