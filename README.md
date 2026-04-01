# CTF - Operace „Nástěnka“ (XSS + Session Hijacking)

## Odevzdané soubory

- **payload.txt** — úspěšný XSS payload, který ukradl cookie
- **cookie.txt** — ukradená administrátorská session cookie
- **flag.txt** — získaný unikátní flag

## Oprava zranitelnosti
Adresář `Oprava/` obsahuje opravenou verzi aplikace:
- Opraven Stored XSS (escapování výstupu)
- Cookie je nyní HttpOnly + Secure
- Přidána Content-Security-Policy hlavička

**Získaný flag:** `CTF{XSS_MASTER_FEF5B40912DD}`
