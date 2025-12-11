# ------------------------------
# STACK SEDERHANA (SINGLE STACK)
# ------------------------------

# Membuat stack kosong
stack = []

# Fungsi untuk menambahkan elemen ke stack (push)
def push(element):
    stack.append(element)
    print(f"{element} ditambahkan ke stack.")

# Fungsi untuk menghapus elemen dari stack (pop)
def pop():
    if not stack:
        print("Stack kosong, tidak bisa pop.")
    else:
        removed = stack.pop()
        print(f"{removed} dihapus dari stack.")

# Fungsi untuk melihat elemen teratas stack (peek)
def peek():
    if not stack:
        print("Stack kosong.")
    else:
        print("Elemen teratas stack:", stack[-1])

# Fungsi untuk menampilkan seluruh stack
def display():
    if not stack:
        print("Stack kosong.")
    else:
        print("Isi stack:", stack)

# ------------------------------
# Contoh penggunaan stack
# ------------------------------
push(10)
push(20)
push(30)
display()

peek()

pop()
display()

peek()
