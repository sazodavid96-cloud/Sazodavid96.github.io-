import tkinter as tk
from tkinter import filedialog
import json
import os

class LinkManager:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title('Link Manager')
        self.links = self.cargar_links()

        # Crear frames
        self.frame_principal = tk.Frame(self.root)
        self.frame_principal.pack(padx=10, pady=10)

        self.frame_links = tk.Frame(self.root)
        self.frame_links.pack(padx=10, pady=10)

        # Crear widgets
        self.label_titulo = tk.Label(self.frame_principal, text='Link Manager', font=('Arial', 18))
        self.label_titulo.pack()

        self.entry_nombre = tk.Entry(self.frame_principal, width=30)
        self.entry_nombre.pack()

        self.entry_link = tk.Entry(self.frame_principal, width=30)
        self.entry_link.pack()

        self.boton_agregar = tk.Button(self.frame_principal, text='Agregar link', command=self.agregar_link)
        self.boton_agregar.pack()

        self.boton_editar = tk.Button(self.frame_principal, text='Editar link', command=self.editar_link)
        self.boton_editar.pack()

        self.boton_eliminar = tk.Button(self.frame_principal, text='Eliminar link', command=self.eliminar_link)
        self.boton_eliminar.pack()

        self.mostrar_links()

    def cargar_links(self):
        try:
            with open('links.json', 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return {}

    def guardar_links(self):
        with open('links.json', 'w') as f:
            json.dump(self.links, f, indent=4)

    def agregar_link(self):
        nombre = self.entry_nombre.get()
        link = self.entry_link.get()
        self.links[nombre] = link
        self.guardar_links()
        self.mostrar_links()

    def editar_link(self):
        # Crear ventana de edición
        self.ventana_edicion = tk.Toplevel(self.root)
        self.ventana_edicion.title('Editar link')

        self.label_nombre = tk.Label(self.ventana_edicion, text='Nombre:')
        self.label_nombre.pack()

        self.entry_nombre_editar = tk.Entry(self.ventana_edicion, width=30)
        self.entry_nombre_editar.pack()

        self.label_link = tk.Label(self.ventana_edicion, text='Link:')
        self.label_link.pack()

        self.entry_link_editar = tk.Entry(self.ventana_edicion, width=30)
        self.entry_link_editar.pack()

        self.boton_guardar_edicion = tk.Button(self.ventana_edicion, text='Guardar', command=self.guardar_edicion)
        self.boton_guardar_edicion.pack()

    def guardar_edicion(self):
        nombre = self.entry_nombre_editar.get()
        link = self.entry_link_editar.get()
        self.links[nombre]