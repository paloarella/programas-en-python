import tkinter as tk
from tkinter import messagebox, ttk
import sqlite3
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os
from datetime import datetime

class TPVApp:
    def __init__(self, master):
        self.master = master
        self.master.title("Sistema TPV")
        self.master.geometry("1000x700")
        self.master.configure(bg="#e6e6e6")
        
        # Inicializar base de datos y widgets
        self.db_init()
        self.create_widgets()
    
    def db_init(self): #conectar con la base de datos ya creada
        try:
            self.connection=sqlite3.connect("users.db")
            self.cursor=self.connection.cursor()
            #crear la tabla productos para gestionar tv si no existe
            self.cursor.execute('''
                        CREATE TABLE IF NOT EXISTS productos(
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            nombre TEXT NOT NULL, 
                            precio REAL NOT NULL, 
                            cantidad INTEGER NOT NULL
                        )        
            ''')
            self.cursor.execute("SELECT COUNT(*) FROM productos")
            if self.cursor.fetchone()[0] == 0: #si la lista está vacía
                productos_default = [
                    ("Producto A", 10.00, 50),
                    ("Producto B", 15.00, 30),
                    ("Producto C", 20.00, 20),
                    ("Producto D", 70.00, 10)                          
                ]
                self.cursor.executemany("INSERT INTO productos (nombre, precio, cantidad) VALUES (?, ?, ?)", productos_default)
                self.connection.commit() #para guardarse en la tabla de datos
        except sqlite3.Error as e:
            messagebox.showerror("Error de Base de Datos", f"Error al conectar a la base de datos:{e}")
            self.master.quit()
        #en la app dbforsqlite borrar la tabla, y guardar cambios para actualizar los datos (nuevos productos)
    
    def cargar_productos(self):
        try:
            self.cursor.execute("SELECT nombre FROM productos")
            productos=[fila[0] for fila in self.cursor.fetchall()] #recabamos todos los registros con fetchall
            return productos
        except sqlite3.Error as e:
            messagebox.showerror("Error de Base de Datos", f"Error al conectar a la base de datos:{e}")
            return []
    
    def agregar_productos(self):
        producto=self.combobox_producto.get()
        cantidad=self.entry_cantidad.get()
        if not producto or not cantidad:
            messagebox.showwarning("Advertencia", "Seleccione un producto y cantidad")
            return
        try:
            cantidad=int(cantidad)
            if cantidad <=0:
                messagebox.showwarning("Advertencia", "La cantidad debe de ser mayor a cero")
                return
        except ValueError:
            messagebox.showwarning("Advertencia", "La Cantidad debe de ser un número entero")
            return
        
        self.cursor.execute("SELECT * FROM productos WHERE nombre =?", (producto,))
        resultado=self.cursor.fetchone()
        if resultado: #consultar existencia
            id_producto, nombre, precio, stock=resultado
            if cantidad > stock:
                messagebox.showwarning("Advertencia", f"Solo hay {stock} unidades disponibles de {nombre}")
            else:
                total=cantidad*precio
                self.tree.insert("", tk.END, values=(id_producto, nombre, precio, cantidad, total))
                self.actualizar_stock(nombre, stock-cantidad)
                self.calcular_total()
                self.limpiar_campos()

    def limpiar_campos(self):
        self.combobox_producto.set("")
        self.entry_cantidad.delete(0,tk.END)
    
    def calcular_total(self):
        total=0
        for item in self.tree.get_children(): #recorremos todos los campos del árbol
            total += float(self.tree.item(item, "values")[4])
        self.label_total.config(text=f"Total: ${total:.2f}")
    
    def actualizar_stock(self, nombre, nuevo_stock): #actualizamos por nombre, pero se podrían de más formas
        self.cursor.execute("UPDATE productos SET cantidad=? WHERE nombre=?", (nuevo_stock, nombre))
        self.connection.commit()
    
    
#---------------------------------------------------------------------------------      
    #métodos para crear y organizar widgets, agregar productos, imprimir tickets, etc.
    def create_product_frame(self):
        self.frame_productos = tk.Frame(self.master, bg="#007bff", bd=2, relief="groove")
        self.frame_productos.place(x=20, y=20, width=300, height=200)
        label_producto_titulo = tk.Label(self.frame_productos, text="Agregar Producto", bg="#007bff", fg="white", font=("Arial", 14, "bold"))
        label_producto_titulo.pack(pady=10)
        
        label_producto = tk.Label(self.frame_productos, text="Producto:", bg="#007bff", fg="white", font=("Arial", 12))
        label_producto.pack()
        self.combobox_producto = ttk.Combobox(self.frame_productos, state="readonly", values=self.cargar_productos())
        self.combobox_producto.pack(pady=5)
        
        label_cantidad = tk.Label(self.frame_productos, text="Cantidad:", bg="#007bff", fg="white", font=("Arial", 12))
        label_cantidad.pack()
        self.entry_cantidad=ttk.Entry(self.frame_productos)
        self.entry_cantidad.pack(pady=5)
        
        btn_agregar = tk.Button(self.frame_productos, text="Agregar al carrito", command=self.agregar_productos, bg="#28a745", fg="white")
        btn_agregar.pack(pady=10)
        
    def create_cart_frame(self):
        self.frame_carrito = tk.Frame(self.master, bg="#ffffff", bd=2, relief="groove")
        self.frame_carrito.place(x=340, y=20, width=620, height=400)
        
        label_carrito_title = tk.Label(self.frame_carrito, text="Carrito de compras:", bg="#ffffff", fg="#000000", font=("Arial", 14, "bold"))
        label_carrito_title.pack(pady=10)
        
        columns = ("ID", "Producto", "Precio", "Cantidad", "Total")
        self.tree = ttk.Treeview(self.frame_carrito, columns=columns, show="headings", height=15)
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=110, anchor="center")
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)
    
    def create_total_frame(self):
        self.frame_total=tk.Frame(self.master, bg="#6C757D", bd=2, relief="groove")
        self.frame_total.place(x=20, y=230, width=300, height=150)
        
        label_total_titulo=tk.Label(self.frame_total, text="Total a Pagar", bg="#6C757D", fg="white", font=("Arial", 14, "bold"))
        label_total_titulo.pack(pady=10)
        
        self.label_total=tk.Label(self.frame_total, text="Total:$0.00", bg="#6C757D", fg="white", font=("Arial", 14, "bold"))
        self.label_total.pack(pady=10)
        
        btn_imprimir=tk.Button(self.frame_total, text="Imprimir Ticket", command=self.imprimir_ticket, bg="#007BFF", fg="white")
        btn_imprimir.pack(pady=10)
        
    def create_widgets(self):
        self.create_product_frame()    
        self.create_cart_frame()
        self.create_total_frame()
        
    def imprimir_ticket(self):
            if not self.tree.get_children():
                messagebox.showwarning("Advertencia", "No hay Productos en el Carrito")
                return
            c=canvas.Canvas("ticket.pdf", pagesize=letter) #permite dibujar en el pdf
            c.setFont("Helvetica", 12)
            c.drawString(30, 750, "tienda xyz -- ticket de compra")
            c.drawString(30, 735, "==============================")
            y=710
            c.drawString(30, y, "Producto")
            c.drawString(150, y, "Precio")
            c.drawString(250, y, "Cantidad")
            c.drawString(350, y, "Total")
            y-=20
            
            total_general = 0
            for item in self.tree.get_children():
                producto=self.tree.item(item, "values")[1]
                precio=self.tree.item(item, "values")[2]
                cantidad=self.tree.item(item, "values")[3]
                total=self.tree.item(item, "values")[4]
                total_general += float(total)
                
                c.drawString(30, y, str(producto))
                c.drawString(150, y, f"${precio}")
                c.drawString(250, y, str(cantidad))
                c.drawString(350, y, f"{total}")
                y-=20
            c.drawString(30,y-10, "=============================")
            c.drawString(250, y-30, f"Total:${total_general:.2f}")
            c.showPage()
            c.save()
            os.startfile("ticket.pdf", "open")
            messagebox.showinfo("Informacion", "Ticket Impreso Exitosamente")
        
    def __del__(self):
            self.connection.close()
        
#ejecutar la aplicación
if __name__ == "__main__" :
    root = tk.Tk()
    app = TPVApp(root)
    root.mainloop()
