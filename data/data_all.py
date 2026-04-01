# ─── Data Produk ──────────────────────────────────────────────────────────────
PRODUCTS = """
Berikut ini list produk beserta detail keterangannya:

# Celana Panjang Pria
* Harga: Rp299.000
* Deskripsi: Beragam pilihan celana panjang pria, mulai dari jeans kasual hingga celana bahan formal.

# Pakaian Wanita
* Harga: Rp189.000
* Deskripsi: Koleksi pakaian wanita yang stylish dan nyaman, termasuk atasan, blouse, dan dress kasual.

# Jaket
* Harga: Rp399.000
* Deskripsi: Jaket dengan berbagai model dan bahan, mulai dari jaket denim, bomber, hingga windbreaker.

# Sepatu
* Harga: Rp450.000
* Deskripsi: Beragam jenis sepatu untuk pria dan wanita, termasuk sneakers, loafers, hingga sepatu formal.

# Tas
* Harga: Rp250.000
* Deskripsi: Pilihan tas fungsional dan modis seperti tas selempang, ransel, atau tote bag.
"""

# ─── Data Promo ───────────────────────────────────────────────────────────────
PROMOS = """
Berikut ini list promo beserta detail keterangannya:
* Senin   : Discount 50% untuk semua produk!
* Selasa  : Gratis ongkir untuk pembelian di atas Rp100.000!
* Rabu    : Buy 2 Get 1 Free untuk semua produk!
* Kamis   : Gratis ongkir untuk pembelian di atas Rp50.000!
* Jumat   : Discount 30% untuk semua produk!
* Sabtu   : Gratis ongkir untuk pembelian di atas Rp75.000!
* Minggu  : Discount 20% untuk semua produk!
"""

print("✅ Data produk dan promo siap!")
print(f"   Produk: {len(PRODUCTS.strip().splitlines())} baris")
print(f"   Promo : {len(PROMOS.strip().splitlines())} baris")