import tkinter as tk
from tkinter import messagebox
import sqlite3 #base de datos

class LogiApp:
    def __init__(self, root):
        self.root = root #ventana
        self.root.title("Sistema de Seguridad")
        self.root.geometry("400x400") #tamaño
        self.root.configure(bg="#f0f0f0") #color    
        
        """Conectar a la base de datos"""
        self.conn = sqlite3.connect('users.db')
        self.cursor = self.conn.cursor() #permitirá ejecutar instrucciones en la base de datos
        self.create_table()
        
        """Mostrar la pantalla de login"""
        self.show_login_screen()
        
    def create_table(self):
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS users(
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            username TEXT NOT NULL UNIQUE, 
                            password TEXT NOT NULL UNIQUE
                            )                
                            ''')
        self.conn.commit()

    def show_login_screen(self): #bd:ancho borde, relief:titpo de borde
        self.clear_screen()
        self.login_frame = tk.Frame(self.root, bg="white", bd=2, relief=tk.SOLID, padx=10, pady=10)
        self.login_frame.pack(padx=20, pady=20) #pack coloca los widgets en el contenedor
        
        tk.Label(self.login_frame, text="Iniciar sesión", font=("Arial", 18), bg="white").grid(row=0, column=0, columnspan=2, pady=10)
        tk.Label(self.login_frame, text="Usuario", bg="white").grid(row=1, column=0, sticky=tk.W, pady=10)
        self.entry_login_username = tk.Entry(self.login_frame, width=30)
        self.entry_login_username.grid(row=1, column=1, pady=5)
        
        tk.Label(self.login_frame, text="Contraseña", bg="white").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.entry_login_password = tk.Entry(self.login_frame, show="*", width=30) #show llena con * para no verse
        self.entry_login_password.grid(row=2, column=1, pady=5)
        
        tk.Button(self.login_frame, text="Iniciar Sesion", command=self.show_login_screen, bg="#007bff", fg="white", width=15).grid(row=3, column=0, columnspan=2, pady=10)
        tk.Button(self.login_frame, text="Registrarse", command=self.show_register_screen, bg="#28a745", fg="white", width=15).grid(row=4, column=0, columnspan=2, pady=10)

    def show_register_screen(self):
        self.clear_screen()
        self.register_frame=tk.Frame(self.root, bg="white", bd=2, relief=tk.SOLID, padx=10, pady=10)
        self.register_frame.pack(padx=20, pady=20)
        tk.Label(self.register_frame, text="Registrar Usuario", font=("Arial", 18), bg="white").grid(row=0, column=0, columnspan=2, pady=10)
        
        tk.Label(self.register_frame, text="Usuario", bg="white").grid(row=1, column=0, sticky=tk.W, pady=10)
        self.entry_register_username = tk.Entry(self.register_frame, width=30)
        self.entry_register_username.grid(row=1, column=1, pady=5)
        tk.Label(self.register_frame, text="Contraseña", bg="white").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.entry_register_password = tk.Entry(self.register_frame, show="*", width=30) #show llena con * para no verse
        self.entry_register_password.grid(row=2, column=1, pady=5)
        tk.Label(self.register_frame, text="Confirmar Contraseña", bg="white").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.entry_register_confirm_password = tk.Entry(self.register_frame, show="*", width=30) #show llena con * para no verse
        self.entry_register_confirm_password.grid(row=3, column=1, pady=5)
        
        tk.Button(self.register_frame, text="Registrarse", command=self.register_user, bg="#007bff", fg="white", width=15).grid(row=4, column=0, columnspan=2, pady=10)
        tk.Button(self.register_frame, text="Volver a ventana anterior", command=self.show_login_screen, bg="#28a745", fg="white", width=15).grid(row=5, column=0, columnspan=2, pady=5)

    def clear_screen(self):
        for widget in self.root.winfo_children(): #destruir todos los widgets hijos que están dentro de la ventana
            widget.destroy()
    
    def register_user(self): #guardar la info dada por el usuario
        username = self.entry_register_username.get()
        password = self.entry_register_password.get()
        confirm_password = self.entry_register_confirm_password.get()
        if not username or not password or not confirm_password: #hacer todos los campos obligatorios
            messagebox.showwarning("Advertencia", "Todos los campos son obligatorios")
            return #sale de la función, y no hace nada
        if password != confirm_password:
            messagebox.showwarning("Error", "Las contraseñas no coinciden")
            return
        try:
            self.cursor.execute('INSERT INTO users(username, password) VALUES(?, ?)', (username, password))
            self.conn.commit() #guardarlo en memoria
            messagebox.showinfo("Exito", "Registro Exitoso")
            self.show_login_screen()
        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "El nombre del usuario ya existe")
            
    def login_user(self):
        username = self.entry_login_username.get()
        password = self.entry_login_password.get()
        if not username or not password: #hacer todos los campos obligatorios
            messagebox.showwarning("Advertencia", "Todos los campos son obligatorios")
            return #sale de la función, y no hace nada
        self.cursor.execute('SELECT * FROM users WHERE username = ? AND password = ? ', (username, password))
        user=self.cursor.fetchone()
        if user:
            messagebox.showinfo("Exito", f"Bienvenido {username}")
        else:
            messagebox.showerror("Error", "Credenciales inválidas")
    
    def __del__(self):
        self.conn.close()

if __name__ == "__main__":
    root = tk.Tk()
    app = LogiApp(root)
    root.mainloop() #para ejecutar/poder ver la ventana
