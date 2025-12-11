# ------------------------------
# DOUBLE STACK (DUA STACK)
# ------------------------------

# Membuat dua stack kosong
stack1 = []
stack2 = []

# Fungsi push untuk stack1
def push1(element):
    stack1.append(element)
    print(f"{element} ditambahkan ke Stack 1.")

# Fungsi push untuk stack2
def push2(element):
    stack2.append(element)
    print(f"{element} ditambahkan ke Stack 2.")

# Fungsi pop untuk stack1
def pop1():
    if not stack1:
        print("Stack 1 kosong, tidak bisa pop.")
    else:
        removed = stack1.pop()
        print(f"{removed} dihapus dari Stack 1.")

# Fungsi pop untuk stack2
def pop2():
    if not stack2:
        print("Stack 2 kosong, tidak bisa pop.")
    else:
        removed = stack2.pop()
        print(f"{removed} dihapus dari Stack 2.")

# Fungsi peek untuk stack1
def peek1():
    if not stack1:
        print("Stack 1 kosong.")
    else:
        print("Elemen teratas Stack 1:", stack1[-1])

# Fungsi peek untuk stack2
def peek2():
    if not stack2:
        print("Stack 2 kosong.")
    else:
        print("Elemen teratas Stack
