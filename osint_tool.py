import requests, re, os, socket

try:
    import phonenumbers
    from phonenumbers import geocoder, carrier
except:
    print("Fai: pip install phonenumbers requests")
    exit()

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
    print("        [ MAXIMO - SOLO VERO ]\n")

# 1 - USERNAME: solo esiste / non esiste + info pubbliche se API le da
def check_user(username):
    print(f"\n[+] USERNAME: {username}")
    # GitHub: API pubblica, 200 esiste, 404 non esiste
    try:
        r = requests.get(f"https://api.github.com/users/{username}", timeout=6)
        if r.status_code == 200:
            j = r.json()
            print(f"  GitHub: ESISTE")
            print(f"    Nome pubblico: {j.get('name')}")
            print(f"    Bio: {j.get('bio')}")
            print(f"    Repo pubblici: {j.get('public_repos')}")
            print(f"    Creato: {j.get('created_at')}")
        elif r.status_code == 404:
            print("  GitHub: NON ESISTE")
        else:
            print(f"  GitHub: non posso dirlo, codice {r.status_code}")
    except Exception as e:
        print(f"  GitHub: errore {e}")

    # Reddit: API pubblica
    try:
        r = requests.get(f"https://www.reddit.com/user/{username}/about.json", headers={"User-Agent": "MAXIMO"}, timeout=6)
        if r.status_code == 200:
            j = r.json().get("data", {})
            print(f"  Reddit: ESISTE")
            print(f"    Karma: {j.get('total_karma')}")
            print(f"    Creato: {j.get('created_utc')}")
        elif r.status_code == 404:
            print("  Reddit: NON ESISTE")
        else:
            print(f"  Reddit: non posso dirlo, codice {r.status_code}")
    except Exception as e:
        print(f"  Reddit: errore {e}")

    # Per Instagram / TikTok non esiste API pubblica senza login, quindi NON li invento
    print("  Instagram / TikTok: non verificabile senza login, non metto finto ESISTE")

# 2 - TELEFONO: solo quello che la libreria Google sa davvero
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
        if op:
            print(f"  Operatore: {op}")
        else:
            print("  Operatore: non rilevabile")
        print(f"  Formato: {phonenumbers.format_number(num, phonenumbers.PhoneNumberFormat.INTERNATIONAL)}")
        print("  Città: non disponibile - un cellulare non ha una città legata al numero")
    except Exception as e:
        print(f"  Non valido: {e}")

# 3 - IP: tutto vero da ip-api.com
def check_ip(ip):
    print(f"\n[+] IP: {ip}")
    try:
        socket.inet_aton(ip)
    except:
        print("  IP non valido")
        return
    try:
        r = requests.get(f"http://ip-api.com/json/{ip}?fields=status,country,regionName,city,zip,isp,org,timezone", timeout=6).json()
        if r.get("status") == "success":
            print(f"  Esiste: SI")
            print(f"  Paese: {r.get('country')}")
            print(f"  Regione: {r.get('regionName')}")
            print(f"  Città: {r.get('city')}")
            print(f"  CAP: {r.get('zip')}")
            print(f"  Provider: {r.get('isp')}")
            print(f"  Org: {r.get('org')}")
            print(f"  Timezone: {r.get('timezone')}")
        else:
            print("  IP non trovato")
    except Exception as e:
        print(f"  Errore: {e}")

# 4 - EMAIL: solo formato + dominio esiste + MX
def check_email(email):
    print(f"\n[+] EMAIL: {email}")
    if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
        print("  Formato: NON VALIDO")
        return
    print("  Formato: VALIDO")
    dominio = email.split("@")[1]
    try:
        r = requests.get(f"https://dns.google/resolve?name={dominio}&type=MX", timeout=6).json()
        if "Answer" in r:
            print(f"  Dominio {dominio}: ESISTE")
            for a in r["Answer"]:
                print(f"    MX: {a['data']}")
        else:
            print(f"  Dominio {dominio}: NON ESISTE / non riceve mail")
    except Exception as e:
        print(f"  Errore controllo dominio: {e}")
    print("  Nota: non posso sapere se questa email esatta è registrata da qualcuno")

while True:
    banner()
    print("1 username social")
    print("2 telefono")
    print("3 IP")
    print("4 email")
    print("0 esci")
    print("")
    scelta = input("Digita un numero: ")
    if scelta == "1":
        check_user(input("\nUsername: "))
    elif scelta == "2":
        check_phone(input("\nTelefono: "))
    elif scelta == "3":
        check_ip(input("\nIP: "))
    elif scelta == "4":
        check_email(input("\nEmail: "))
    elif scelta == "0":
        break
    else:
        print("Numero non valido!")
    input("\nPremi INVIO per tornare alla home...")
