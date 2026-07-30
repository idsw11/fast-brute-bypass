import time
passwords = ["123", "qwerty", "secret", "admin", "god", "root"]
correct = "god"

popitki = 0
for p in passwords:
    if p == correct:
        print("[+] УСПЕХ")
        break
    else:
        popitki = popitki + 1

        if popitki == 3:
            print("[!] Внимание: 3 неудачных попытки! Обходим блок, спим 3 секунды...")
            time.sleep(3)
            popitki = 0