import tkinter as tk


def bouton_arrondi(parent, texte, commande, w=180, h=40,
                   bg="#00ffcc", fg="#1e1e2f", hover="#00ddaa"):
    canvas = tk.Canvas(parent, width=w, height=h, bg="#1e1e2f",
                       highlightthickness=0, bd=0)
    canvas.pack(pady=6)

    rayon = h // 2
    rect_id = _rounded_rect(canvas, 0, 0, w, h, rayon, fill=bg, outline="")
    text_id = canvas.create_text(w // 2, h // 2, text=texte,
                                 font=("Arial", 12, "bold"), fill=fg)

    def on_click(event):
        commande()

    def on_enter(event):
        canvas.itemconfig(rect_id, fill=hover)

    def on_leave(event):
        canvas.itemconfig(rect_id, fill=bg)

    canvas.tag_bind(rect_id, "<Button-1>", on_click)
    canvas.tag_bind(text_id, "<Button-1>", on_click)
    canvas.tag_bind(rect_id, "<Enter>", on_enter)
    canvas.tag_bind(text_id, "<Enter>", on_enter)
    canvas.tag_bind(rect_id, "<Leave>", on_leave)
    canvas.tag_bind(text_id, "<Leave>", on_leave)

    return canvas


def _rounded_rect(canvas, x1, y1, x2, y2, r, **kwargs):
    points = [
        x1 + r, y1,
        x2 - r, y1,
        x2, y1,
        x2, y1 + r,
        x2, y2 - r,
        x2, y2,
        x2 - r, y2,
        x1 + r, y2,
        x1, y2,
        x1, y2 - r,
        x1, y1 + r,
        x1, y1,
    ]
    return canvas.create_polygon(points, smooth=True, **kwargs)
