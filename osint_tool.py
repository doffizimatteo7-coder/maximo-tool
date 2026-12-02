import requests, re, os, socket, json, hashlib, random, string, ipaddress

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
    print("        [ MAXIMO - WELCOME USER - V5 FINAL ]\n")

def check_user(username):
    username = username.strip().replace("@", "").replace(" ", "")
    print(f"\n[+] USERNAME: {username}\n")
    print("--- CONTROLLO SOCIAL ---\n")
    try:
        r = requests.get(f"https://www.tiktok.com/oembed?url=https://www.tiktok.com/@{username}", headers=HEADERS, timeout=8)
        if r.status_code == 200 and "author_name" in r.text:
            j = r.json()
            print(f"! TikTok: https://www.tiktok.com/@{username}")
            print(f"    Nome: {j.get('author_name')}")
        else:
            print(f"X TikTok: https://www.tiktok.com/@{username}")
    except:
        print(f"? TikTok: errore")
    siti = [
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
            frasi_non_esiste = ["couldn't find", "page not found", "this page isn't available", "sorry, this page", "user not found", "pagina non trovata", "non è disponibile", "this account doesn't exist", "profile not found", "utente non trovato", "nobody on reddit goes by that name"]
            non_esiste = any(x in testo for x in frasi_non_esiste)
            if r.status_code == 404 or non_esiste:
                print(f"X {nome}: {url}")
                continue
            if r.status_code in [200, 301, 302]:
                print(f"! {nome}: {url}")
                trovati += 1
                if nome == "GitHub":
                    try:
                        j = requests.get(f"https://api.github.com/users/{username}", headers=HEADERS, timeout=6).json()
                        if "login" in j:
                            print(f"    Bio: {j.get('bio') or 'Nessuna bio'}")
                            print(f"    Follower: {j.get('followers')} | Seguiti: {j.get('following')} | Repo: {j.get('public_repos')}")
                    except: pass
            else:
                print(f"? {nome}: bloccato (codice {r.status_code}) - {url}")
        except:
            print(f"? {nome}: errore - {url}")
    print(f"\n[RISULTATO] Trovato su {trovati} social + TikTok sopra")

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
    try: socket.inet_aton(ip)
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

def check_mail_breach():
    mail = input("\n  Tua mail: ").strip()
    if "@" not in mail:
        print("  Mail non valida"); return
    try:
        r = requests.get(f"https://haveibeenpwned.com/api/v3/breachedaccount/{mail}", headers={"User-Agent":"MAXIMO"}, timeout=10)
        if r.status_code == 200:
            data = r.json()
            print(f"\n  ⚠️ TROVATA in {len(data)} breach!")
            for b in data[:5]: print(f"   - {b['Name']} ({b['BreachDate']})")
        elif r.status_code == 404:
            print("\n  ✅ Non trovata in nessun breach noto")
        else:
            print(f"  Riprova su haveibeenpwned.com - codice {r.status_code}")
    except Exception as e: print(f"  Errore: {e}")

def check_pw_breach():
    pw = input("\n  Password da testare: ")
    if not pw: return
    sha1 = hashlib.sha1(pw.encode()).hexdigest().upper()
    prefix, suffix = sha1[:5], sha1[5:]
    try:
        r = requests.get(f"https://api.pwnedpasswords.com/range/{prefix}", timeout=10)
        for line in r.text.splitlines():
            h, count = line.split(":")
            if h == suffix:
                print(f"\n  ⚠️ Vista {count} volte nei leak! CAMBIALA")
                return
        print("\n  ✅ Non trovata nei leak noti")
    except Exception as e: print(f"  Errore: {e}")

def gen_password():
    try: lung = int(input("\n  Lunghezza (12-32): ") or 16)
    except: lung = 16
    lung = max(12, min(32, lung))
    chars = string.ascii_letters + string.digits + "!@#$%^&*-_"
    pw = ''.join(random.choice(chars) for _ in range(lung))
    print(f"\n  Password: {pw}")

def check_sito():
    dominio = input("\n  Dominio (es. google.com): ").strip().replace("https://","").replace("http://","").split("/")[0]
    if not dominio: return
    try:
        ip = socket.gethostbyname(dominio)
        print(f"  IP: {ip}")
    except: print("  Dominio non risolto")
    try:
        r = requests.get(f"https://{dominio}", timeout=8)
        print(f"  Stato: {r.status_code} - Online ✅ - Server: {r.headers.get('Server','n/d')}")
    except Exception as e: print(f"  Offline / bloccato: {e}")

def check_link():
    url = input("\n  Link sospetto: ").strip()
    if not url: return
    flags = []
    if "@" in url: flags.append("Contiene @ - trucco phishing")
    if re.search(r"\d+\.\d+\.\d+\.\d+", url): flags.append("Usa IP invece di nome - sospetto")
    if url.startswith("http://"): flags.append("Non ha HTTPS")
    if len(url) > 120: flags.append("URL lunghissimo - sospetto")
    if not flags:
        print("\n  ✅ Nessun red flag evidente, ma non mettere password se non sei sicuro")
    else:
        print("\n  ⚠️ RED FLAG:")
        for f in flags: print(f"   - {f}")

def mio_ip():
    try:
        d = requests.get("https://ipapi.co/json/", timeout=10).json()
        print(f"\n  TUO IP: {d.get('ip')}")
        print(f"  Città: {d.get('city')} - {d.get('region')}")
        print(f"  Paese: {d.get('country_name')}")
        print(f"  Provider: {d.get('org')}")
    except Exception as e: print(f"  Errore: {e}")

def forza_password():
    pw = input("\n  Password da valutare: ")
    if not pw: return
    punteggio = 0
    consigli = []
    if len(pw) >= 12: punteggio += 2
    elif len(pw) >= 8: punteggio += 1
    else: consigli.append("Troppo corta, minimo 12 caratteri")
    if re.search(r"[A-Z]", pw): punteggio += 1
    else: consigli.append("Aggiungi una lettera MAIUSCOLA")
    if re.search(r"[a-z]", pw): punteggio += 1
    else: consigli.append("Aggiungi una lettera minuscola")
    if re.search(r"[0-9]", pw): punteggio += 1
    else: consigli.append("Aggiungi un numero")
    if re.search(r"[!@#$%^&*\-_]", pw): punteggio += 1
    else: consigli.append("Aggiungi un simbolo tipo ! @ #")
    if pw.lower() in ["password","123456","qwerty","ciao123","password123"]:
        punteggio = 0
        consigli.append("Questa è tra le più usate al mondo!")
    print(f"\n  Punteggio: {punteggio}/6")
    if punteggio >= 5: print("  💪 FORTE - Ottima")
    elif punteggio >= 3: print("  ⚠️ MEDIA - Si può migliorare")
    else: print("  ❌ DEBOLE - Cambiala subito")
    for c in consigli: print(f"   - {c}")

def whois_dominio():
    dominio = input("\n  Dominio (es. google.com): ").strip().replace("https://","").replace("http://","").split("/")[0]
    if not dominio: return
    try:
        r = requests.get(f"https://rdap.org/domain/{dominio}", timeout=10).json()
        print(f"\n  Dominio: {r.get('ldhName')}")
        for ev in r.get("events", []):
            print(f"  {ev.get('eventAction')}: {ev.get('eventDate')}")
    except Exception as e:
        print(f"  Errore / RDAP non disponibile: {e}")

def dns_completo():
    dominio = input("\n  Dominio (es. google.com): ").strip().replace("https://","").replace("http://","").split("/")[0]
    if not dominio: return
    for tipo in ["A","MX","TXT","NS"]:
        try:
            r = requests.get(f"https://dns.google/resolve?name={dominio}&type={tipo}", timeout=6).json()
            print(f"\n  [{tipo}]:")
            if "Answer" in r:
                for a in r["Answer"]: print(f"   - {a['data']}")
            else: print("   Nessun record")
        except Exception as e: print(f"  Errore {tipo}: {e}")

def espandi_link():
    url = input("\n  Link corto (es. bit.ly/xxx): ").strip()
    if not url.startswith("http"): url = "https://" + url
    try:
        r = requests.head(url, headers=HEADERS, timeout=8, allow_redirects=True)
        print(f"\n  Link originale: {url}")
        print(f"  Dove porta davvero: {r.url}")
        print(f"  Stato: {r.status_code}")
        if r.url != url:
            print("  ⚠️ Attenzione: ti stava reindirizzando altrove!")
        else:
            print("  ✅ Nessun redirect strano")
    except Exception as e: print(f"  Errore: {e}")

def email_usa_e_getta():
    email = input("\n  Email da controllare: ").strip()
    if "@" not in email:
        print("  Mail non valida"); return
    dominio = email.split("@")[1].lower()
    usa_e_getta = ["tempmail.com","10minutemail.com","guerrillamail.com","mailinator.com","yopmail.com","temp-mail.org","sharklasers.com","trashmail.com","fakeinbox.com","dispostable.com","getnada.com","mintemail.com"]
    if dominio in usa_e_getta:
        print(f"\n  ⚠️ {dominio} è una mail USA E GETTA / TEMPORANEA")
        print("  Non usarla per account importanti, scade e la può prendere chiunque")
    else:
        print(f"\n  ✅ {dominio} non è nella lista delle temp-mail più famose")
        print("  Vuol dire che sembra una mail normale (gmail, outlook, libero, ecc.)")

def calcola_subnet():
    ip = input("\n  IP + CIDR (es. 192.168.1.10/24): ").strip()
    if "/" not in ip: ip = ip + "/24"
    try:
        net = ipaddress.ip_network(ip, strict=False)
        print(f"\n  Rete: {net.network_address}")
        print(f"  Broadcast: {net.broadcast_address}")
        print(f"  Maschera: {net.netmask}")
        print(f"  Host totali: {net.num_addresses}")
        print(f"  Primo host: {list(net.hosts())[0] if net.num_addresses>2 else 'n/d'}")
        print(f"  Ultimo host: {list(net.hosts())[-1] if net.num_addresses>2 else 'n/d'}")
    except Exception as e: print(f"  Errore: {e} - usa formato 192.168.1.1/24")

def genera_hash():
    testo = input("\n  Testo / parola da hashare: ")
    if not testo: return
    print(f"\n  MD5: {hashlib.md5(testo.encode()).hexdigest()}")
    print(f"  SHA1: {hashlib.sha1(testo.encode()).hexdigest()}")
    print(f"  SHA256: {hashlib.sha256(testo.encode()).hexdigest()}")
    print("\n  A cosa serve? Se scarichi un file, confronti il suo hash con quello ufficiale. Se è diverso, il file è stato modificato.")

def info_browser():
    try:
        d = requests.get("https://httpbin.org/user-agent", headers=HEADERS, timeout=8).json()
        print(f"\n  Come ti vedono i siti:")
        print(f"  User-Agent: {d.get('user-agent')}")
        print(f"  IP: visto con opzione [10]")
        print(f"  Consiglio: se usi Termux, i siti ti vedono come Android, è normale")
    except Exception as e: print(f"  Errore: {e}")

def sicurezza_sito():
    dominio = input("\n  Sito (es. google.com): ").strip().replace("https://","").replace("http://","").split("/")[0]
    if not dominio: return
    try:
        r = requests.get(f"https://{dominio}", timeout=8)
        h = r.headers
        print(f"\n  Sito: {dominio} - Stato: {r.status_code}")
        print(f"  HTTPS: ✅" if r.url.startswith("https") else "  HTTPS: ❌")
        print(f"  HSTS: {'✅' if 'Strict-Transport-Security' in h else '❌ Mancante'}")
        print(f"  X-Content-Type-Options: {'✅' if 'X-Content-Type-Options' in h else '❌ Mancante'}")
        print(f"  X-Frame-Options: {'✅' if 'X-Frame-Options' in h else '❌ Mancante'}")
        print(f"  Server: {h.get('Server','nascosto')}")
    except Exception as e: print(f"  Errore: {e}")

while True:
    banner()
    print("  [ 1 ]  USERNAME SOCIAL")
    print("  [ 2 ]  TELEFONO")
    print("  [ 3 ]  IP")
    print("  [ 4 ]  EMAIL")
    print("  [ 5 ]  MAIL RUBATA? (BREACH)")
    print("  [ 6 ]  PASSWORD TRAPPELATA?")
    print("  [ 7 ]  GENERA PASSWORD")
    print("  [ 8 ]  SITO ONLINE / DOMINIO")
    print("  [ 9 ]  LINK PHISHING?")
    print("  [ 10 ] IL MIO IP")
    print("  [ 11 ] FORZA PASSWORD")
    print("  [ 12 ] WHOIS DOMINIO")
    print("  [ 13 ] DNS COMPLETO")
    print("  [ 14 ] ESPANDI LINK CORTO")
    print("  [ 15 ] EMAIL USA E GETTA?")
    print("  [ 16 ] CALCOLA SUBNET")
    print("  [ 17 ] GENERA HASH")
    print("  [ 18 ] INFO BROWSER / USER-AGENT")
    print("  [ 19 ] SICUREZZA SITO")
    print("  [ 0 ]  ESCI")
    print("")
    scelta = input("  MAXIMO > Scegli un numero: ").strip()
    if scelta == "1": check_user(input("\n  Username (senza @): "))
    elif scelta == "2": check_phone(input("\n  Telefono (es. +393331234567): "))
    elif scelta == "3": check_ip(input("\n  IP (es. 8.8.8.8): "))
    elif scelta == "4": check_email(input("\n  Email: "))
    elif scelta == "5": check_mail_breach()
    elif scelta == "6": check_pw_breach()
    elif scelta == "7": gen_password()
    elif scelta == "8": check_sito()
    elif scelta == "9": check_link()
    elif scelta == "10": mio_ip()
    elif scelta == "11": forza_password()
    elif scelta == "12": whois_dominio()
    elif scelta == "13": dns_completo()
    elif scelta == "14": espandi_link()
    elif scelta == "15": email_usa_e_getta()
    elif scelta == "16": calcola_subnet()
    elif scelta == "17": genera_hash()
    elif scelta == "18": info_browser()
    elif scelta == "19": sicurezza_sito()
    elif scelta == "0":
        print("\n  Ciao da MAXIMO!")
        break
    else:
        print("\n  Numero non valido!")
    input("\n  Premi INVIO per tornare alla HOME...")
