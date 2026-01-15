# Inisialisasi variabel untuk permainan
user_health = 100
potion = 25
damage = 40

# Menampilkan alur output dari permainan
print(f"Kamu adalah pemain baru dengan kesehatan {user_health}")
user_health = user_health + potion
print(f"Kamu sudah meminum suatu ramuan, kesehatan kamu sekarang adalah {user_health}")
user_health = user_health - damage
print(f"Kamu diserang oleh monster, kesehatan kamu sekarang adalah {user_health}")