import requests, re, os, socket, json

try:
    import phonenumbers
    from phonenumbers import geocoder, carrier
except:
    print("Fai: pip install phonenumbers requests")
    exit()

HEADERS = {"User-Agent": "Mozilla/5.0 (Linux; Android 10) AppleWebKit/537.36 Chrome/120 Mobile Safari/537.36"}

def banner():
    os.system("clear")
    print("""
███╗   ███╗ █████╗ ██╗  ██╗██╗███╗   ███╗ ██████╗ 
████╗ ████║██╔══██╗╚██╗██╔╝██║████╗ ████║██╔═══██╗
██╔████╔██║███████║ ╚███╔╝ ██║██╔████╔██║██║   ██║
██║╚██╔╝██║██╔══██║ ██╔██╗ ██║██║╚██╔╝██║██║   ██║
██║ ╚═╝ ██║██║  ██║██╔╝ ██╗██║██║ ╚═╝ ██║╚██████╔╝
╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝     ╚═╝ ╚═════╝ 
    """)
    print("        [ MAXIMO - WELCOME USER ]\n")
    print("        [ ! = ESISTE | X = NON ESISTE | ? = BLOCCATO ]\n")

def check_user(username):
    username = username.strip().replace("@", "").replace(" ", "")
    print(f"\n[+] USERNAME: {username}\n")
    print("--- CONTROLLO SOCIAL ---\n")

    siti = [
        ("TikTok", f"https://www.tiktok.com/@{username}"),
        ("Instagram", f"https://www.instagram.com/{username}/"),
        ("YouTube", f"https://www.youtube.com/@{username}"),
        ("Twitch", f"https://www.twitch.tv/{username}"),
        ("GitHub", f"https://github.com/{username}"),
        ("Twitter / X", f"https://x.com/{username}"),
        ("Facebook", f"https://www.facebook.com/{username}"),
        ("Reddit", f"https://www.reddit.com/user/{username}/"),
        ("Pinterest", f"https://www.pinterest.com/{username}/"),
        ("Spotify", f"https://open.spotify.com/user/{username}"),
    ]

    trovati = 0
    for nome, url in siti:
        try:
            r = requests.get(url, headers=HEADERS, timeout=8, allow_redirects=True)
            testo = r.text.lower()

            frasi_non_esiste = [
                "couldn't find", "page not found", "this page isn't available",
                "sorry, this page", "user not found", "pagina non trovata",
                "non è disponibile", "this account doesn't exist",
                "profile not found", "utente non trovato",
                "nobody on reddit goes by that name"
            ]
            non_esiste = any(x in testo for x in frasi_non_esiste)

            if r.status_code == 404 or non_esiste:
                print(f"X {nome}: {url}")
                continue

            if r.status_code in [200, 301, 302]:
                print(f"! {nome}: {url}")
                trovati += 1

                # --- DETTAGLI UTILI ---
                if nome == "GitHub":
                    try:
                        j = requests.get(f"https://api.github.com/users/{username}", headers=HEADERS, timeout=6).json()
                        if "login" in j:
                            print(f"    Bio: {j.get('bio') or 'Nessuna bio'}")
                            print(f"    Follower: {j.get('followers')} | Seguiti: {j.get('following')} | Repo: {j.get('public_repos')}")
                            print(f"    Creato: {str(j.get('created_at'))[:10]} | Luogo: {j.get('location') or 'Non detto'}")
                    except: pass

                if nome == "TikTok":
                    try:
                        m = re.search(r'"followerCount":(\d+)', r.text)
                        m2 = re.search(r'"followingCount":(\d+)', r.text)
                        m3 = re.search(r'"signature":"(.*?)"', r.text)
                        m4 = re.search(r'"nickname":"(.*?)"', r.text)
                        if m4: print(f"    Nome: {m4.group(1)}")
                        if m3: print(f"    Bio: {m3.group(1)[:150]}")
                        if m: print(f"    Follower: {m.group(1)}")
                        if m2: print(f"    Seguiti: {m2.group(1)}")
                        if not m and not m3:
                            print(f"    Dettagli bloccati da TikTok, ma il profilo ESISTE - aprilo nel browser")
                    except: pass

                if nome == "YouTube":
                    try:
                        m = re.search(r'"subscriberCountText".*?"simpleText":"([^"]+)"', r.text)
                        m2 = re.search(r'"title":"([^"]+)","subtitle"', r.text)
                        if m2: print(f"    Nome canale: {m2.group(1)}")
                        if m: print(f"    Iscritti: {m.group(1)}")
                    except: pass

                if nome == "Twitch":
                    try:
                        if "isLiveBroadcast" in r.text:
                            live = "LIVE" if '"isLiveBroadcast":true' in r.text else "Offline"
                            print(f"    Stato: {live}")
                    except: pass

            else:
                print(f"? {nome}: bloccato (codice {r.status_code}) - {url}")
        except Exception as e:
            print(f"? {nome}: errore - {url}")

    print(f"\n[RISULTATO] Trovato su {trovati}/{len(siti)} social")
    if trovati == 0:
        print("Questo username sembra libero ovunque!")

def check_phone(numero):
    print(f"\n[+] TELEFONO: {numero}")
    n = re.sub(r'\D', '', numero)
    if not numero.startswith("+"):
        numero = "+39" + n
    try:
        num = phonenumbers.parse(numero, None)
        print(f"  Valido: {phonenumbers.is_valid_number(num)}")
        print(f"  Possibile: {phonenumbers.is_possible_number(num)}")
        print(f"  Paese: {geocoder.country_name_for_number(num, 'it')}")
        op = carrier.name_for_number(num, 'it')
        if op: print(f"  Operatore: {op}")
        print(f"  Formato: {phonenumbers.format_number(num, phonenumbers.PhoneNumberFormat.INTERNATIONAL)}")
    except Exception as e:
        print(f"  Non valido: {e}")

def check_ip(ip):
    print(f"\n[+] IP: {ip}")
    try:
        socket.inet_aton(ip)
    except:
        print("  IP non valido"); return
    try:
        r = requests.get(f"http://ip-api.com/json/{ip}?fields=status,country,regionName,city,zip,isp,org,timezone", timeout=6).json()
        if r.get("status") == "success":
            print(f"  Paese: {r.get('country')} | Regione: {r.get('regionName')} | Città: {r.get('city')}")
            print(f"  CAP: {r.get('zip')} | Provider: {r.get('isp')}")
            print(f"  Org: {r.get('org')} | Fuso: {r.get('timezone')}")
        else: print("  IP non trovato")
    except Exception as e: print(f"  Errore: {e}")

def check_email(email):
    print(f"\n[+] EMAIL: {email}")
    if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
        print("  Formato: NON VALIDO"); return
    print("  Formato: VALIDO")
    dominio = email.split("@")[1]
    try:
        r = requests.get(f"https://dns.google/resolve?name={dominio}&type=MX", timeout=6).json()
        if "Answer" in r:
            print(f"  Dominio {dominio}: ESISTE")
            for a in r["Answer"]: print(f"    MX: {a['data']}")
        else: print(f"  Dominio {dominio}: NON ESISTE")
    except Exception as e: print(f"  Errore: {e}")

# --- MENU NUOVO ---
while True:
    banner()
    print("  [ 1 ]  USERNAME SOCIAL  -> ! / X + Bio + Follower")
    print("  [ 2 ]  TELEFONO         -> Valido + Paese + Operatore")
    print("  [ 3 ]  IP               -> Città + Provider")
    print("  [ 4 ]  EMAIL            -> Dominio vero o falso")
    print("  [ 0 ]  ESCI")
    print("")
    scelta = input("  MAXIMO > Scegli un numero: ").strip()

    if scelta == "1":
        check_user(input("\n  Username (senza @): "))
    elif scelta == "2":
        check_phone(input("\n  Telefono (es. +393331234567): "))
    elif scelta == "3":
        check_ip(input("\n  IP (es. 8.8.8.8): "))
    elif scelta == "4":
        check_email(input("\n  Email: "))
    elif scelta == "0":
        print("\n  Ciao da MAXIMO!")
        break
    else:
        print("\n  Numero non valido!")

    input("\n  Premi INVIO per tornare alla HOME...")
