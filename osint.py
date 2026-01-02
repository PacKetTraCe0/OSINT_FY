import urllib.parse
import time

print('''
lvl0 = busqueda muy basica
lvl1 = busqueda basica
lvl2 = busqueda media
lvl3 = busqueda completa
RECOMENDACION: USAR TODAS PARA MUCHA MAS INFO.
''')

nivel = input("ELEGI UN NIVEL: ")

nombre = input("NOMBRE: ").capitalize().strip()
apellido = input("APELLIDO: ").capitalize().strip()
segundo_nombre = input("SEGUNDO NOMBRE: ").capitalize().strip()
ciudad = input("CIUDAD: ").title().strip()
dni = input("DNI: ")
full = f"{nombre} {apellido} {segundo_nombre}"

print(f"armando busqueda OSINT: {full}")
time.sleep(1.5)

req = []
if nivel == "0":
    print("ARMANDO BUSQUEDAS OSINT lvl0...")
    req = [
        f'"{full}"',
        f'"{full}" "{ciudad}"',
        f'"{full}" -site:facebook.com -site:instagram.com', 
        f'intitle:"{full}"',
        f'allintext: "{full}" "{ciudad}"'
    ]
elif nivel == "1":
    print("ARMANDO BUSQUEDAS OSINT lvl1...")
    req = [
        f'site:instagram.com "{full}"',
        f'site:facebook.com "{full}"',
        f'site:linkedin.com "{full}"',
        f'"{full}" "@gmail.com"',
        f'"{full}" "@hotmail.com"'
    ]
elif nivel == "2":
    print("ARMANDO BUSQUEDAS OSINT lvl2...")
    req = [
        f'"{full}" filetype:pdf',
        f'"{full}" filetype:doc OR filetype:docx',
        f'"{full}" filetype:xls OR filetype:xlsx',
        f'intext:"{dni}" intext:"{full}"',
        f'"{full}" "{dni}" "{ciudad}"'
    ]
elif nivel == "3":
    print("ARMANDO BUSQUEDAS OSINT lvl3...")
    req = [
        
        f'site:github.com "{full}"',
        f'site:gitlab.com "{full}"',
        f'site:pastebin.com "{full}"',
        
        
        f'site:*.gov "{full}"',
        f'site:*.gob "{full}"',
        
        
        f'site:reddit.com "{full}"',
        f'site:stackoverflow.com "{full}"',
        
        
        f'intitle:"index of" "{full}"',
        
       
        f'"{full}" AND (CV OR "curriculum vitae" OR "hoja de vida")',
        f'"{full}" AND (teléfono OR "phone number" OR "celular")',
        
        
        f'filetype:txt "{dni}"',
        f'filetype:log "{full}"'
    ]

for q in req:
    url = "https://www.google.com/search?q=" + urllib.parse.quote(q) 
    print(f"url armada:", url)





