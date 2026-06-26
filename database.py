# database.py
import os

class Node:
    def __init__(self, data):
        self.data, self.next = data, None

class LinkedList:
    def __init__(self):
        self.head = None
    def append(self, data):
        if not self.head: self.head = Node(data); return
        curr = self.head
        while curr.next: curr = curr.next
        curr.next = Node(data)

class Stack:
    def __init__(self):
        self.items = []
    
    def push(self, item):
        self.items.append(item)
    
    def pop(self):
        return self.items.pop() if self.items else None

def load_data():
    ll = LinkedList()
    if not os.path.exists("jadwal.csv"):
        with open("jadwal.csv", "w") as f: f.write("id,hari,matkul,dosen,jam,ruang\n")
        return ll
    with open("jadwal.csv", "r") as f:
        for line in f.readlines()[1:]:
            if line.strip() and "," in line:
                p = line.strip().split(",")
                ll.append({"id":p[0], "hari":p[1], "matkul":p[2], "dosen":p[3], "jam":p[4], "ruang":p[5]})
    return ll

def save_data(ll):
    with open("jadwal.csv", "w") as f:
        f.write("id,hari,matkul,dosen,jam,ruang\n")
        curr = ll.head
        while curr:
            j = curr.data
            f.write(f"{j['id']},{j['hari']},{j['matkul']},{j['dosen']},{j['jam']},{j['ruang']}\n")
            curr = curr.next