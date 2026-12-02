from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from pathlib import Path

from app.core.database import engine, Base
from app.routers import auth

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Mandados Intel",
    description="Sistema de inteligência e gestão de mandados de prisão",
    version="0.1.0",
)

app.include_router(auth.router)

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
                        alert(err.detail || 'Erro ao fazer login');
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
    <head><meta charset="UTF-8"><title>Dashboard | Mandados Intel</title>
    <script src="https://cdn.tailwindcss.com"></script></head>
    <body class="bg-gray-50 min-h-screen">
        <nav class="bg-blue-900 text-white p-4">
            <div class="container mx-auto flex justify-between items-center">
                <h1 class="text-xl font-bold">Mandados Intel</h1>
                <button onclick="logout()" class="bg-blue-800 px-4 py-2 rounded">Sair</button>
            </div>
        </nav>
        <main class="container mx-auto p-8">
            <h2 class="text-2xl font-bold mb-4">Dashboard</h2>
            <p>Bem-vindo ao sistema. Base pronta para gestão de mandados.</p>
        </main>
        <script>
            async function logout() {
                await fetch('/api/auth/logout', {method: 'POST'});
                window.location.href = '/login';
            }
        </script>
    </body>
    </html>
    """
