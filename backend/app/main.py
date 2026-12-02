from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session

from app.core.database import engine, Base, SessionLocal
from app.models.user import User
from app.models.mandado import Pessoa, Endereco, Mandado
from app.routers import auth
from app.routers.mandados import router as mandados_router

Base.metadata.create_all(bind=engine)

# Seed de exemplo
def seed_data():
    db: Session = SessionLocal()
    if db.query(Mandado).count() == 0:
        p1 = Pessoa(nome="João da Silva", nome_mae="Maria da Silva")
        p2 = Pessoa(nome="Carlos Oliveira", nome_mae="Ana Oliveira")
        db.add_all([p1, p2])
        db.flush()

        e1 = Endereco(pessoa_id=p1.id, logradouro="Rua das Flores", numero="123", bairro="Centro", cidade="Blumenau", latitude=-26.9194, longitude=-49.0661)
        e2 = Endereco(pessoa_id=p2.id, logradouro="Av. Brasil", numero="456", bairro="Velha", cidade="Blumenau", latitude=-26.9100, longitude=-49.0700)
        db.add_all([e1, e2])

        m1 = Mandado(numero="MP-2026-001", pessoa_id=p1.id, status="ativo", prioridade="alta")
        m2 = Mandado(numero="MP-2026-002", pessoa_id=p2.id, status="ativo", prioridade="media")
        db.add_all([m1, m2])
        db.commit()
    db.close()

seed_data()

app = FastAPI(
    title="Mandados Intel",
    description="Sistema de inteligência e gestão de mandados de prisão",
    version="0.1.0",
)

app.include_router(auth.router)
app.include_router(mandados_router)

@app.get("/", response_class=HTMLResponse)
async def root():
    return """
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head>
        <meta charset="UTF-8">
        <title>Mandados Intel</title>
        <script src="https://cdn.tailwindcss.com"></script>
    </head>
    <body class="bg-gray-100 flex items-center justify-center min-h-screen">
        <div class="text-center">
            <h1 class="text-4xl font-bold text-blue-900 mb-4">Mandados Intel</h1>
            <p class="text-gray-600 mb-6">Sistema de inteligência e gestão de mandados de prisão</p>
            <a href="/login" class="bg-blue-900 text-white px-6 py-3 rounded-xl font-semibold hover:bg-blue-800">Entrar no Sistema</a>
        </div>
    </body>
    </html>
    """

@app.get("/login", response_class=HTMLResponse)
async def login_page():
    return """
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head>
        <meta charset="UTF-8">
        <title>Login | Mandados Intel</title>
        <script src="https://cdn.tailwindcss.com"></script>
    </head>
    <body class="bg-gray-100 flex items-center justify-center min-h-screen">
        <div class="w-full max-w-md bg-white rounded-3xl shadow-xl p-8">
            <div class="text-center mb-8">
                <div class="w-16 h-16 bg-blue-900 rounded-2xl mx-auto flex items-center justify-center mb-4">
                    <span class="text-white font-bold text-3xl">MI</span>
                </div>
                <h1 class="text-3xl font-bold text-gray-800">Mandados Intel</h1>
                <p class="text-gray-500 mt-1">Gestão e Inteligência de Mandados</p>
            </div>
            <form id="loginForm" class="space-y-5">
                <div>
                    <label class="block text-sm font-medium text-gray-700 mb-1">E-mail</label>
                    <input type="email" id="email" required class="w-full border border-gray-300 focus:border-blue-500 rounded-2xl px-4 py-3 text-sm">
                </div>
                <div>
                    <label class="block text-sm font-medium text-gray-700 mb-1">Senha</label>
                    <input type="password" id="password" required class="w-full border border-gray-300 focus:border-blue-500 rounded-2xl px-4 py-3 text-sm">
                </div>
                <button type="submit" class="w-full bg-blue-900 hover:bg-blue-800 text-white font-semibold py-3.5 rounded-2xl transition text-sm">
                    Entrar
                </button>
            </form>
            <p class="text-center text-xs text-gray-500 mt-6">Acesso restrito • MVP local</p>
        </div>
        <script>
            document.getElementById('loginForm').addEventListener('submit', async function(e) {
                e.preventDefault();
                const email = document.getElementById('email').value;
                const password = document.getElementById('password').value;
                try {
                    const res = await fetch('/api/auth/login', {
                        method: 'POST',
                        headers: {'Content-Type': 'application/json'},
                        body: JSON.stringify({email, password})
                    });
                    if (!res.ok) {
                        const err = await res.json();
                        const msg = Array.isArray(err.detail) ? err.detail[0].msg : (err.detail || 'Erro ao fazer login');
                        alert(msg);
                        return;
                    }
                    window.location.href = '/dashboard';
                } catch (err) {
                    alert('Erro de conexão');
                }
            });
        </script>
    </body>
    </html>
    """

@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard():
    return """
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head>
        <meta charset="UTF-8">
        <title>Dashboard | Mandados Intel</title>
        <script src="https://cdn.tailwindcss.com"></script>
        <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
        <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
        <style>
            #map { height: 500px; border-radius: 12px; }
        </style>
    </head>
    <body class="bg-gray-50 min-h-screen">
        <nav class="bg-blue-900 text-white p-4">
            <div class="container mx-auto flex justify-between items-center">
                <h1 class="text-xl font-bold">Mandados Intel</h1>
                <div class="space-x-6">
                    <a href="/dashboard" class="hover:underline">Início</a>
                    <a href="#" class="hover:underline">Mandados</a>
                    <a href="#" class="hover:underline">Novo</a>
                    <button onclick="logout()" class="bg-blue-800 px-4 py-2 rounded hover:bg-blue-700">Sair</button>
                </div>
            </div>
        </nav>

        <main class="container mx-auto p-6">
            <h2 class="text-2xl font-bold mb-4">Visão Operacional</h2>

            <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
                <div class="lg:col-span-2">
                    <div id="map" class="shadow-lg"></div>
                </div>
                <div class="bg-white rounded-xl shadow p-4">
                    <h3 class="font-bold mb-3">Mandados Ativos</h3>
                    <div id="lista" class="space-y-3 text-sm"></div>
                </div>
            </div>
        </main>

        <script>
            const map = L.map('map').setView([-26.9194, -49.0661], 13);
            L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
                attribution: '&copy; OpenStreetMap'
            }).addTo(map);

            async function carregar() {
                const res = await fetch('/api/mandados/');
                const dados = await res.json();
                const lista = document.getElementById('lista');
                lista.innerHTML = '';

                dados.forEach(m => {
                    if (m.lat && m.lng) {
                        const marker = L.marker([m.lat, m.lng]).addTo(map);
                        marker.bindPopup(`
                            <b>${m.numero}</b><br>
                            ${m.pessoa}<br>
                            ${m.endereco}<br>
                            <span class="text-xs">Status: ${m.status} | Prioridade: ${m.prioridade}</span>
                        `);
                    }

                    const div = document.createElement('div');
                    div.className = 'border-b pb-2';
                    div.innerHTML = `<b>${m.numero}</b> — ${m.pessoa}<br><span class="text-gray-500">${m.endereco || 'Sem endereço'}</span>`;
                    lista.appendChild(div);
                });
            }

            carregar();

            async function logout() {
                await fetch('/api/auth/logout', {method: 'POST'});
                window.location.href = '/login';
            }
        </script>
    </body>
    </html>
    """
