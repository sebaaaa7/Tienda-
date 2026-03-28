from flask import Flask, render_template, redirect, url_for
from postgrest import SyncPostgrestClient

app = Flask(__name__)

# DATOS REALES DE TU CAPTURA
URL_BASE = "https://rwdvbdqddtoxtwwriqmo.supabase.co/rest/v1"
# Copia toda la Anon Key (la que empieza con eyJ...) de tu pantalla de Supabase
ANON_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InJ3ZHZiZHFkZHRveHR3d3JpcW1vIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzQ2NjMxOTgsImV4cCI6MjA5MDIzOTE5OH0.4EHtlVv-Ccu7KXI48J2xe11RPVj6cjdC-QZHzg5MFZI" # (Asegúrate de copiarla TODA con el botón Copy de tu imagen)

# Conexión configurada correctamente
client = SyncPostgrestClient(URL_BASE, headers={
    "apikey": ANON_KEY, 
    "Authorization": f"Bearer {ANON_KEY}"
})

@app.route('/')
def index():
    try:
        res = client.table("productos").select("*").execute()
        return render_template('index.html', productos=res.data)
    except Exception as e:
        return f"Error: {e}"

@app.route('/vender/<int:id>')
def vender(id):
    res = client.table("productos").select("stock").eq("id", id).execute()
    if res.data:
        stock_actual = res.data[0]['stock']
        if stock_actual > 0:
            client.table("productos").update({"stock": stock_actual - 1}).eq("id", id).execute()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)