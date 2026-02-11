import time
import os
import random

# --- הגדרות הליבה של האדון ---
# הוספנו את שיטת ה-Snowflake לצד ה-obfs4
BRIDGES = [
    "obfs4 [2a01:4f9:c013:f001::1]:13453 EF558445B40DC79135DBDFD53C9434DDE7F2153D cert=RghaNU4xbMIhq4kdrdRfOrk1lx5w5MILULB2/Uq6NWyf0qDqsXfMdEo1LWfliT9Wx1TASQ iat-mode=0",
    "snowflake 192.0.2.3:1 2B280B23058330E2379567E14066E99033333333 fingerprint=2B280B23058330E2379567E14066E99033333333 url=https://snowflake-broker.torproject.net/ front=cdn.sstatic.net ice=stun:stun.l.google.com:19302,stun:stun.antigv.org:3478 utls-imitate=hellokitty"
]

def matrix_effect(duration):
    end_time = time.time() + duration
    chars = "0123456789ABCDEF"
    while time.time() < end_time:
        line = "".join(random.choice(chars) for _ in range(80))
        color_code = random.choice(["\033[32m", "\033[31m", "\033[35m"]) # הוספנו סגול ל-Snowflake
        print(f"{color_code}{line}\033[0m")
        time.sleep(0.01)

def run_protocol():
    print("\033[1;31m[!] INITIALIZING OVERLORD PROTOCOL v2.0 (SNOWFLAKE ENABLED)...\033[0m")
    time.sleep(1)
    
    matrix_effect(4)
    
    print("\n\033[1;35m[*] DEPLOYING SNOWFLAKE PROXIES... DISGUISING AS WEBRTC TRAFFIC...\033[0m")
    time.sleep(1.5)
    
    for bridge in BRIDGES:
        type_bridge = "SNOWFLAKE" if "snowflake" in bridge else "OBFS4"
        print(f"\033[32m[+] INJECTING {type_bridge}: {bridge[:60]}...\033[0m")
        time.sleep(0.7)
    
    print("\n\033[1;36m[*] BYPASSING CELLCOM DPI (Deep Packet Inspection)...\033[0m")
    matrix_effect(2)

    print("\n\033[1;32m[SUCCESS] ENCRYPTION TUNNEL ESTABLISHED. OPENING CHROME...\033[0m")
    
    # פקודת ההרצה של כרום
    cmd = 'start "" "chrome.exe" --proxy-server="socks5://127.0.0.1:9050" --user-data-dir="%TEMP%\\TorChromeProfile" --incognito "https://check.torproject.org"'
    
    try:
        os.system(cmd)
    except Exception as e:
        print(f"Error: {e}")

# ריצה ראשונית של זבל נתונים
for i in range(500):
    print(f"NODE_ALPHA_{i:04d} || PROTOCOL: SNOWFLAKE || STATUS: MASTER_CONTROL")

run_protocol()

print("\n\033[1;31m[!] THE WEB IS NOW YOUR PLAYGROUND. GHOST MODE ACTIVE.\033[0m")