<div align="center">

# 📊 TableCihuy ✨

**Bikin tabel di terminal, gampang dan cihuy!** 🚀

![Python](https://img.shields.io/badge/Python-3.6%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-0-brightgreen?style=for-the-badge)
![Output](https://img.shields.io/badge/Output-Terminal-black?style=for-the-badge&logo=gnubash&logoColor=white)

[📖 Pengenalan](#-pengenalan) •
[⚙️ Fungsi](#️-fungsi) •
[🛠️ Cara Menggunakan](#️-cara-menggunakan) •
[💡 Contoh](#-contoh-penggunaan)

</div>

---

## 📖 Pengenalan

**TableCihuy** adalah library Python sederhana untuk membuat tabel bergaris berbasis teks. Cukup siapkan judul kolom dan isinya, TableCihuy yang akan merapikannya.

```text
+--------+-----------+----------+
|  Nama  | Peringkat |  Kelas   |
+--------+-----------+----------+
| Raihan |     1     | X SIJA 2 |
+--------+-----------+----------+
```

### 🌟 Fitur

| | Fitur | Keterangan |
|:-:|---|---|
| 📏 | **Lebar otomatis** | Lebar kolom mengikuti teks terpanjang |
| 🎯 | **Rata tengah** | Semua teks diposisikan di tengah sel |
| ↔️ | **Padding fleksibel** | Jarak dalam sel bisa diatur |
| 🪶 | **Ringan** | Tanpa library tambahan |

---

## ⚙️ Fungsi

### `buatTabel(headers, body, padding=2)`

Menyusun header dan isi kolom menjadi tabel, lalu **mengembalikannya sebagai string**.

| Parameter | Tipe | Default | Keterangan |
|---|---|:-:|---|
| `headers` | `list` | wajib | Daftar judul kolom |
| `body` | `list[list]` | wajib | Isi tabel **per kolom**, urutannya sama dengan `headers` |
| `padding` | `int` | `2` | Total spasi tambahan di tiap kolom (dibagi ke kiri dan kanan) |

**↩️ Return:** `str` berisi tabel, atau `"Parameter Error!"` jika parameternya tidak sesuai. Gunakan `print()` untuk menampilkannya.

> [!NOTE]
> Isi `headers` dan `body` otomatis diubah menjadi **string**, jadi angka bisa langsung dipakai.

> [!IMPORTANT]
> Fungsi mengembalikan `"Parameter Error!"` jika:
> - Jumlah list di `body` **kurang** dari jumlah `headers`.
> - Jumlah data antar kolom **tidak sama**.
>
> Jika jumlah list di `body` lebih banyak dari `headers`, kelebihannya diabaikan.

---

## 🛠️ Cara Menggunakan

**1️⃣ Clone repository** (ganti `USERNAME` dengan username GitHub pemilik repository)

```bash
git clone https://github.com/USERNAME/TableCihuy.git
cd TableCihuy
```

**2️⃣ Import fungsinya** di file Python yang berada satu folder dengan `tabel.py`

```python
from tabel import buatTabel
```

**3️⃣ Buat dan tampilkan tabel** 🎉

```python
print(buatTabel(headers, body))
```

---

## 💡 Contoh Penggunaan

### 🏆 Tabel Peringkat

```python
from tabel import buatTabel

headers = ["Nama", "Peringkat", "Kelas"]
body = [
    ["Raihan", "Arfi", "Putu"],              # kolom "Nama"
    ["1", "2", "3"],                         # kolom "Peringkat"
    ["X SIJA 2", "X SIJA 1", "X SIJA 3"],    # kolom "Kelas"
]

print(buatTabel(headers, body))
```

**Output:**

```text
+--------+-----------+----------+
|  Nama  | Peringkat |  Kelas   |
+--------+-----------+----------+
| Raihan |     1     | X SIJA 2 |
+--------+-----------+----------+
|  Arfi  |     2     | X SIJA 1 |
+--------+-----------+----------+
|  Putu  |     3     | X SIJA 3 |
+--------+-----------+----------+
```

### ↔️ Mengatur Padding

Memakai `headers` dan `body` yang sama:

```python
print(buatTabel(headers, body, padding=6))
```

**Output:**

```text
+------------+---------------+--------------+
|    Nama    |   Peringkat   |    Kelas     |
+------------+---------------+--------------+
|   Raihan   |       1       |   X SIJA 2   |
+------------+---------------+--------------+
|    Arfi    |       2       |   X SIJA 1   |
+------------+---------------+--------------+
|    Putu    |       3       |   X SIJA 3   |
+------------+---------------+--------------+
```

### 🛒 Data Berupa Angka

```python
from tabel import buatTabel

print(buatTabel(
    ["Barang", "Harga", "Stok"],
    [
        ["Pensil", "Buku Tulis"],
        [2000, 5000],  # angka bisa langsung dipakai
        [50, 30],
    ],
))
```

**Output:**

```text
+------------+-------+------+
|   Barang   | Harga | Stok |
+------------+-------+------+
|   Pensil   | 2000  |  50  |
+------------+-------+------+
| Buku Tulis | 5000  |  30  |
+------------+-------+------+
```

### 🚫 Parameter Tidak Sesuai

```python
from tabel import buatTabel

# kolom "Peringkat" tidak ada
print(buatTabel(["Nama", "Peringkat"], [["Raihan", "Arfi"]]))

# jumlah data antar kolom tidak sama
print(buatTabel(["Nama", "Peringkat"], [["Raihan", "Arfi"], [1]]))
```

**Output:**

```text
Parameter Error!
Parameter Error!
```

---

<div align="center">

Dibuat dengan ❤️ dan 🐍

⭐ **Suka dengan TableCihuy? Kasih bintang, ya!** ⭐

</div>
