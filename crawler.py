#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Web Downloader / Ethical Crawler
Descarga recursos públicos desde un dominio específico.
USO: python crawler.py
"""

import os
import socket
import requests
from urllib.parse import urljoin, urlparse
from bs4 import BeautifulSoup

# Extensiones válidas
VALID_EXTS = [
    ".html", ".htm", ".php", ".asp", ".aspx", ".jsp", ".cfm",
    ".css", ".js", ".xml", ".json",
    ".jpg", ".jpeg", ".png", ".gif", ".svg", ".ico", ".bmp", ".tiff",
    ".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx",
    ".odt", ".ods", ".odp", ".rtf", ".txt", ".md",
    ".mp3", ".wav", ".ogg", ".flac", ".aac",
    ".mp4", ".avi", ".mkv", ".mov", ".wmv", ".webm",
    ".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"
]

# Diccionario de rutas comunes (ejemplo educativo)
COMMON_PATHS = [
    "index.php", "index.html", "home.php", "login.php", "admin/",
    "uploads/", "backup/", "config.php", "robots.txt", "sitemap.xml"
]

def server_info(url):
    parsed = urlparse(url)
    host = parsed.netloc
    try:
        ip = socket.gethostbyname(host)
    except:
        ip = "Unknown"

    print("\n=== Información del Servidor ===")
    print(f"Host: {host}")
    print(f"IP: {ip}")
    try:
        r = requests.head(url, timeout=5)
        print("Encabezados del servidor:")
        for k, v in r.headers.items():
            print(f"  {k}: {v}")
    except:
        print("No se pudieron obtener encabezados.\n")
    print("===============================\n")

def create_folder(url):
    domain = urlparse(url).netloc.replace(":", "_")
    if not os.path.exists(domain):
        os.makedirs(domain)
    return domain

def download_file(url, folder):
    try:
        r = requests.get(url, stream=True, timeout=10)
        if r.status_code == 200:
            filename = os.path.basename(urlparse(url).path)
            if not filename:
                filename = "index.html"
            filepath = os.path.join(folder, filename)
            with open(filepath, "wb") as f:
                for chunk in r.iter_content(1024):
                    f.write(chunk)
            print(f"[+] Guardado: {filepath}")
    except Exception as e:
        print(f"[-] Error al descargar {url}: {e}")

def crawl(url, visited, folder, depth=0, max_depth=2):
    if url in visited or depth > max_depth:
        return
    visited.add(url)

    try:
        r = requests.get(url, timeout=10)
    except Exception as e:
        print(f"[-] Error abriendo {url}: {e}")
        return

    content_type = r.headers.get("Content-Type", "")
    if "text/html" not in content_type:
        download_file(url, folder)
        return

    # Guardar HTML
    page_name = os.path.basename(urlparse(url).path)
    if not page_name:
        page_name = "index.html"
    filepath = os.path.join(folder, page_name)
    with open(filepath, "w", encoding="utf-8", errors="ignore") as f:
        f.write(r.text)
    print(f"[+] HTML guardado: {filepath}")

    # Analizar enlaces
    soup = BeautifulSoup(r.text, "html.parser")
    for tag in soup.find_all(["a", "img", "script", "link", "source"]):
        attr = "href" if tag.name in ["a", "link"] else "src"
        link = tag.get(attr)
        if not link:
            continue
        abs_url = urljoin(url, link)
        path = urlparse(abs_url).path.lower()
        if any(path.endswith(ext) for ext in VALID_EXTS):
            download_file(abs_url, folder)
        elif urlparse(abs_url).netloc == urlparse(url).netloc:
            crawl(abs_url, visited, folder, depth+1, max_depth)

def brute_force_paths(base_url, folder):
    print("\n[+] Iniciando búsqueda en rutas comunes...")
    for path in COMMON_PATHS:
        url = urljoin(base_url, path)
        try:
            r = requests.get(url, timeout=5)
            if r.status_code == 200:
                print(f"[!] Encontrado: {url}")
                if any(url.lower().endswith(ext) for ext in VALID_EXTS):
                    download_file(url, folder)
        except:
            continue

if __name__ == "__main__":
    start_url = input("Ingrese la URL inicial: ").strip()
    server_info(start_url)
    folder = create_folder(start_url)

    # Rastreo normal
    crawl(start_url, set(), folder)

    # "Fuerza bruta" con diccionario de rutas comunes
    brute_force_paths(start_url, folder)

    print("\n[✓] Extracción finalizada.")
