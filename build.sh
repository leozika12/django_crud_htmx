#!/usr/bin/env bash

set -e

# Instalar dependências Python
pip install -r requirements.txt

# Instalar dependências Node
cd node
npm ci

# Compilar Tailwind CSS
npm run build

cd ..

# Coletar arquivos estáticos
python manage.py collectstatic --noinput

# Aplicar migrações no PostgreSQL
python manage.py migrate --noinput