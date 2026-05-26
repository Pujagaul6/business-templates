"""
Business Page Generator — Generate HTML from template + config
Usage: python3 generate.py config.json output.html
"""
import json, sys, os
from datetime import datetime

TEMPLATE_PATH = os.path.join(os.path.dirname(__file__), "template-umkm.html")

# Sample config — edit this or load from JSON
DEFAULT_CONFIG = {
    "store_name": "Toko Listrik Jaya",
    "tagline": "Solusi Kebutuhan Listrik & Elektrik Terlengkap",
    "meta_description": "Toko listrik terlengkap di Tulungagung. Kabel, lampu, MCB, instalasi, dan kebutuhan elektrik lainnya.",
    "keywords": "toko listrik, elektrik, kabel, lampu, mcb, tulungagung",
    "emoji": "⚡",
    "primary_color": "#4f46e5",
    "secondary_color": "#7c3aed",
    "wa_number": "6281234567890",
    "wa_message": "Halo, saya tertarik dengan produk Anda",
    "open_hours": "Senin - Sabtu: 08.00 - 17.00",
    "address": "Jl. Raya Tulungagung No. 123, Tulungagung, Jawa Timur",
    "phone": "0812-3456-7890",
    "email": "tokolistrikjaya@gmail.com",
    "about_text": "Toko Listrik Jaya telah melayani kebutuhan elektrik masyarakat Tulungagung sejak 2010. Kami menyediakan berbagai macam produk elektrik berkualitas dengan harga terjangkau. Didukung oleh tenaga ahli berpengalaman, kami siap membantu kebutuhan instalasi dan konsultasi listrik Anda.",
    "about_emoji": "🏪",
    "stats": [
        {"value": "15+", "label": "Tahun Pengalaman", "color": "indigo"},
        {"value": "5000+", "label": "Pelanggan Puas", "color": "green"},
        {"value": "500+", "label": "Produk Tersedia", "color": "blue"},
        {"value": "24 Jam", "label": "Layanan Darurat", "color": "purple"}
    ],
    "services": [
        {"icon": "💡", "name": "Lampu & LED", "desc": "Lampu LED, neon, spotlight, dan berbagai jenis penerangan berkualitas"},
        {"icon": "🔌", "name": "Kabel & Konektor", "desc": "Kabel NYM, NYY, NYA, tray kabel, dan aksesoris kelistrikan"},
        {"icon": "⚙️", "name": "Instalasi Listrik", "desc": "Jasa instalasi listrik rumah, gedung, dan industri oleh teknisi bersertifikat"},
        {"icon": "🔧", "name": "Panel & MCB", "desc": "Panel listrik, MCB, RCCB, isolator, dan komponen pengaman"},
        {"icon": "🏗️", "name": "Kontraktor Listrik", "desc": "Pengerjaan proyek instalasi skala kecil hingga besar"},
        {"icon": "🛠️", "name": "Service & Perbaikan", "desc": "Perbaikan instalasi, pengecekan kabel, dan troubleshooting listrik"}
    ],
    "gallery": ["💡", "🔌", "⚙️", "🏗️", "🔧", "📦", "🏪", "⚡"],
    "reviews": [
        {"stars": 5, "name": "Budi S.", "text": "Pelayanan ramah, harga bersaing. Langganan beli lampu dan kabel di sini."},
        {"stars": 5, "name": "Siti R.", "text": "Teknisi datang tepat waktu, instalasi rapi. Sangat recommended!"},
        {"stars": 4, "name": "Ahmad K.", "text": "Produk lengkap, dari MCB sampai kabel ada semua. Tempatnya juga mudah dijangkau."}
    ],
    "maps_embed_id": "!1m18!1m12!1m3!1d3949.0!2d111.9!3d-8.0!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x0%3A0x0!2zOMKwMDAnMDAuMCJTIDExMcKwNTQnMDAuMCJF!5e0!3m2!1sid!2sid!4v1234567890",
    "cta_text": "Konsultasi gratis! Kami siap membantu kebutuhan listrik Anda.",
    "year": datetime.now().year
}


def generate(config=None, output="index.html"):
    if config is None:
        config = DEFAULT_CONFIG
    
    with open(TEMPLATE_PATH, 'r') as f:
        template = f.read()
    
    # Replace simple variables
    for key, value in config.items():
        if isinstance(value, (str, int)):
            template = template.replace("{{ " + key + " }}", str(value))
    
    # Handle stats
    stats_html = ""
    for s in config.get("stats", []):
        stats_html += f'''
                    <div class="bg-{s['color']}-50 p-4 rounded-xl text-center">
                        <div class="text-2xl font-bold text-{s['color']}-600">{s['value']}</div>
                        <div class="text-sm text-gray-500">{s['label']}</div>
                    </div>'''
    template = template.replace("{% for stat in stats %}" + 
        template[template.find("{% for stat in stats %}"):template.find("{% endfor %}") + len("{% endfor %}")]
        .replace("{% for stat in stats %}", "").replace("{% endfor %}", ""), 
        stats_html)
    
    # Handle services
    services_html = ""
    for s in config.get("services", []):
        services_html += f'''
                <div class="bg-gray-50 rounded-2xl p-6 hover:shadow-lg transition fade-in">
                    <div class="text-4xl mb-4">{s['icon']}</div>
                    <h3 class="font-bold text-lg text-gray-800 mb-2">{s['name']}</h3>
                    <p class="text-gray-500 text-sm">{s['desc']}</p>
                </div>'''
    
    # Handle gallery
    gallery_html = ""
    for g in config.get("gallery", []):
        gallery_html += f'''
                <div class="bg-gray-200 rounded-xl aspect-square flex items-center justify-center text-4xl hover:scale-105 transition cursor-pointer">
                    {g}
                </div>'''
    
    # Handle reviews
    reviews_html = ""
    for r in config.get("reviews", []):
        stars = "⭐" * r['stars']
        reviews_html += f'''
                <div class="bg-gray-50 rounded-2xl p-6 fade-in">
                    <div class="flex gap-1 mb-3">{stars}</div>
                    <p class="text-gray-600 text-sm mb-4">"{r['text']}"</p>
                    <div class="font-semibold text-gray-800">{r['name']}</div>
                </div>'''
    
    # Clean Jinja blocks
    import re
    template = re.sub(r'\{%.*?%\}', '', template)
    
    # Replace remaining sections
    template = template.replace(
        '<div class="bg-gray-200 rounded-2xl h-80 flex items-center justify-center">\n                <span class="text-6xl">{{ about_emoji }}</span>\n            </div>',
        f'<div class="bg-gray-200 rounded-2xl h-80 flex items-center justify-center">\n                <span class="text-6xl">{config.get("about_emoji", "🏪")}</span>\n            </div>'
    )
    
    with open(output, 'w') as f:
        f.write(template)
    
    print(f"Generated: {output}")
    print(f"Store: {config['store_name']}")
    print(f"File size: {os.path.getsize(output)} bytes")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as f:
            config = json.load(f)
        output = sys.argv[2] if len(sys.argv) > 2 else "index.html"
        generate(config, output)
    else:
        generate(output="demo-toko-listrik.html")
