from django.shortcuts import render

def index(request):
    # Data dummy produk HP - nanti bisa diambil dari database
    produk = [
        {
            'nama': 'iPhone 16 Pro Max',
            'harga': 'Rp 22.999.000',
            'stok': 'Tersedia',
            'gambar': 'https://picsum.photos/seed/apple16/300/380',
            'spesifikasi': 'Chip A18 Pro · 256GB · Layar 6.9"'
        },
        {
            'nama': 'Samsung Galaxy S25 Ultra',
            'harga': 'Rp 19.999.000',
            'stok': 'Tersedia',
            'gambar': 'https://picsum.photos/seed/samsung25/300/380',
            'spesifikasi': 'Snapdragon 8 Elite · 512GB · Layar 6.9"'
        },
        {
            'nama': 'Xiaomi 15 Ultra',
            'harga': 'Rp 14.999.000',
            'stok': 'Tersedia',
            'gambar': 'https://picsum.photos/seed/xiaomi15/300/380',
            'spesifikasi': 'Snapdragon 8 Elite · 512GB · Layar 6.73"'
        },
        {
            'nama': 'OPPO Find X8 Pro',
            'harga': 'Rp 12.999.000',
            'stok': 'Habis',
            'gambar': 'https://picsum.photos/seed/oppofind/300/380',
            'spesifikasi': 'Dimensity 9400 · 256GB · Layar 6.78"'
        },
        {
            'nama': 'Vivo X200 Pro',
            'harga': 'Rp 11.499.000',
            'stok': 'Tersedia',
            'gambar': 'https://picsum.photos/seed/vivox200/300/380',
            'spesifikasi': 'Dimensity 9400 · 512GB · Layar 6.78"'
        },
        {
            'nama': 'Realme GT 7 Pro',
            'harga': 'Rp 8.999.000',
            'stok': 'Tersedia',
            'gambar': 'https://picsum.photos/seed/realme7/300/380',
            'spesifikasi': 'Snapdragon 8 Elite · 256GB · Layar 6.78"'
        },
    ]
    # render = baca template HTML, kirim data produk ke sana
    return render(request, 'toko/index.html', {'produk': produk})