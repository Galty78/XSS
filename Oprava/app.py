from flask import Flask, render_template, request, make_response
import html

app = Flask(__name__)

# Seznam příspěvků (simulace databáze)
posts = []

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        message = request.form.get('message', '')
        if message.strip():
            # === OPRAVA XSS ===
            # Místo nebezpečného renderování raw HTML escapujeme vstup
            safe_message = html.escape(message)
            posts.append(safe_message)

    # === OPRAVA SESSION HIJACKING ===
    resp = make_response(render_template('index.html', posts=posts))

    # Správné nastavení cookie (HttpOnly brání krádeži přes XSS)
    if request.cookies.get('auth_session'):
        resp.set_cookie(
            'auth_session',
            request.cookies.get('auth_session'),
            httponly=True,      # Nejdůležitější ochrana proti XSS
            secure=False,       # False, protože CTF běží přes HTTP
            samesite='Lax',
            path='/'
        )

    # Extra ochrana - Content Security Policy
    resp.headers['Content-Security-Policy'] = "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self';"

    return resp

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
