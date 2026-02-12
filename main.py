import tkinter as tk
import random
import os
import sys
from PIL import Image, ImageTk

# ---------- IMAGENES ----------
imagenes_no = [
    "assets/images/no_1.png",
    "assets/images/no_2.png",
    "assets/images/no_3.png",
    "assets/images/no_4.png",
    "assets/images/no_5.png",
    "assets/images/no_6.png",
    "assets/images/no_7.png",
    "assets/images/no_8.png",
    "assets/images/no_9.png",
    "assets/images/no_10.png",
    "assets/images/no_11.png",
    "assets/images/no_12.png",
    "assets/images/no_13.png",
    "assets/images/no_14.png",
    "assets/images/no_15.png",
    "assets/images/no_16.png",
    "assets/images/no_17.png"
]

# ---------- MENSAJES ----------
mensajes_no = [
    "¿Segura? 😡",
    "Piénsalo bien 🙄",
    "Te doy una ultima oportunidad 😒",
    "Te equivocaste de botón 🥰",
    "Revisa de nuevo la pregunta 😅",
    "Respuesta no válida ❌",
    "Intenta otra vez 😶",
    "¿Segura que quieres elegir eso? 😬",
    "Esa no era la idea…",
    "Opción poco recomendable 😐",
    "Sistema en desacuerdo 🤖",
    "Selección cuestionable 🤨",
    "Vuelve a intentarlo 🥲",
    "Es mejor que te rindas 😋"
]

indice_img = 0
indice_msg = 0

# ---------- FUNCIONES ----------
def dijo_si():
    ventana.withdraw()

    final = tk.Toplevel(ventana)
    final.title("💖")
    final.geometry("500x300")
    final.resizable(False, False)

    texto_final = tk.Label(
        final,
        text="Sabía que dirías que sí, mi amor 🥰\n\nGracias por hacerme tan feliz.",
        font=("Arial", 14),
        justify="center"
    )
    texto_final.pack(expand=True)

    boton_cerrar = tk.Button(
        final,
        text="Cerrar 💌",
        font=("Arial", 11),
        command=ventana.destroy,
        bg="#5B9BD5",
        activebackground="#4C73B7",
        bd=0
    )
    boton_cerrar.pack(pady=10)

    frame_gifs = tk.Frame(final)
    frame_gifs.pack(pady=10)

    gif_izq_label = tk.Label(frame_gifs)
    gif_centro_label = tk.Label(frame_gifs)
    gif_der_label = tk.Label(frame_gifs)

    gif_izq_label.pack(side="left", padx=20)
    gif_centro_label.pack(side="left", padx=20)
    gif_der_label.pack(side="left", padx=20)

    def cargar_gif(ruta, w, h):
        frames = []
        try:
            gif = Image.open(ruta)
            try:
                while True:
                    frame = gif.copy().resize((w, h), Image.LANCZOS)
                    frames.append(ImageTk.PhotoImage(frame))
                    gif.seek(len(frames))
            except EOFError:
                pass
        except Exception as e:
            print(f"Error cargando GIF {ruta}: {e}")
        return frames

    frames_izq = cargar_gif(resource_path("assets/gifs/gif_left.gif"), 100, 100)
    frames_centro = cargar_gif(resource_path("assets/gifs/gif_center.gif"), 110, 110)
    frames_der = cargar_gif(resource_path("assets/gifs/gif_right.gif"), 100, 100)

    def animar_todos(i=0):
        if frames_izq and frames_centro and frames_der:
            gif_izq_label.configure(image=frames_izq[i % len(frames_izq)])
            gif_centro_label.configure(image=frames_centro[i % len(frames_centro)])
            gif_der_label.configure(image=frames_der[i % len(frames_der)])

            final.after(90, animar_todos, i + 1)

    animar_todos()

def dijo_no():
    global indice_img, indice_msg, img_actual

    # cambiar imagen
    try:
        img = Image.open(resource_path(imagenes_no[indice_img]))
        img = img.resize((140, 140), Image.LANCZOS)
        img_actual = ImageTk.PhotoImage(img)
        label_img.config(image=img_actual)
        label_img.image = img_actual
    except Exception as e:
        print(f"Error cargando imagen: {e}")

    # cambiar texto
    mensaje.config(text=mensajes_no[indice_msg])

    # avanzar índices en ciclo
    indice_img = (indice_img + 1) % len(imagenes_no)
    indice_msg = (indice_msg + 1) % len(mensajes_no)

    mover_boton_no()

def mover_boton_no():
    ventana.update_idletasks()

    # -------- área del texto --------
    tx = mensaje.winfo_x()
    ty = mensaje.winfo_y()
    tw = mensaje.winfo_width()
    th = mensaje.winfo_height()

    # -------- área del botón SI --------
    sx = boton_si.winfo_x()
    sy = boton_si.winfo_y()
    sw = boton_si.winfo_width()
    sh = boton_si.winfo_height()

    # -------- área de la imagen (frame) --------
    ix = frame_img.winfo_x()
    iy = frame_img.winfo_y()
    iw = frame_img.winfo_width()
    ih = frame_img.winfo_height()

    # -------- tamaño del botón NO --------
    bw = boton_no.winfo_width()
    bh = boton_no.winfo_height()

    # tamaño real de la ventana
    w = ventana.winfo_width()
    h = ventana.winfo_height()

    while True:
        x = random.randint(10, w - bw - 10)
        y = random.randint(10, h - bh - 10)

        choca_texto = not (
            x + bw < tx or
            x > tx + tw or
            y + bh < ty or
            y > ty + th
        )

        choca_si = not (
            x + bw < sx or
            x > sx + sw or
            y + bh < sy or
            y > sy + sh
        )

        choca_img = not (
            x + bw < ix or
            x > ix + iw or
            y + bh < iy or
            y > iy + ih
        )

        # si no choca con ninguno, es válido
        if not choca_texto and not choca_si and not choca_img:
            break

    boton_no.place(x=x, y=y)

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

ventana = tk.Tk()
ventana.title("💖")
ventana.geometry("400x300")
ventana.resizable(False, False)

# ---------- CONTENEDOR DE IMAGEN ----------
frame_img = tk.Frame(ventana, width=200, height=140)
frame_img.place(x=100, y=10)
frame_img.pack_propagate(False)

# ---------- IMAGEN ----------
try:
    img = Image.open(resource_path("assets/images/intro_image.png"))
    img = img.resize((200, 140), Image.LANCZOS)
    img_actual = ImageTk.PhotoImage(img)
except Exception as e:
    print(f"Error cargando imagen inicial: {e}")
    img_actual = None

label_img = tk.Label(frame_img, image=img_actual)
label_img.pack(expand=True)
label_img.image = img_actual

# -------- TEXTO --------
mensaje = tk.Label(
    ventana,
    text="Hola, mi amor..."
         "\n Estaba aquí pensando, y quería saber si..."
         "\n¿Quieres ser mi San Valentín este año también? :)",
    font=("Arial", 12),
    justify="center",
    anchor="center"
)
mensaje.place(relx=0.5, rely=0.5, anchor="n")

# -------- BOTONES --------
boton_si = tk.Button(
    ventana,
    text="Sí",
    font=("Segoe UI", 10, "bold"),
    width=8,
    bg="#7CDBA8",
    activebackground="#5FCB92",
    bd=0,
    command=dijo_si
)

boton_si.place(x=90, y=220)

boton_no = tk.Button(
    ventana,
    text="No",
    font=("Segoe UI", 10, "bold"),
    width=8,
    bg="#FF8A8A",
    activebackground="#FF6B6B",
    bd=0,
    command=dijo_no
)

boton_no.place(x=220, y=220)

ventana.mainloop()