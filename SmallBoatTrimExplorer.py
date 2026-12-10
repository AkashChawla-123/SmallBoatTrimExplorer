import tkinter as tk

class SmallBoatTrimExplorer(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Small Boat Trim Explorer [Python Tkinter]")
        self.geometry("840x520")
        self.configure(bg="#F0F4F8")
        self.resizable(False, False)

        self.cargo_pos = tk.IntVar(value=0)  # -50 (Bow) to +50 (Stern)

        self._build_ui()
        self._redraw_canvas()

    def _build_ui(self):
        header = tk.Frame(self, bg="#F0F4F8")
        header.pack(fill=tk.X, padx=24, pady=(20, 10))

        tk.Label(header, text="Small Boat Trim Explorer Lab", font=("Segoe UI", 16, "bold"), fg="#1E293B", bg="#F0F4F8").pack(anchor="w")
        tk.Label(header, text="Shift cargo weight fore and aft to observe longitudinal trim and boat attitude.", font=("Segoe UI", 10), fg="#64748B", bg="#F0F4F8").pack(anchor="w")

        workspace = tk.Frame(self, bg="#F0F4F8")
        workspace.pack(fill=tk.BOTH, expand=True, padx=24, pady=(0, 10))

        container = tk.Frame(workspace, bg="white", relief=tk.SOLID, bd=1)
        container.pack(side=tk.LEFT, padx=(0, 16), pady=10)

        self.canvas = tk.Canvas(container, width=440, height=360, bg="#FFFFFF", highlightthickness=0)
        self.canvas.pack(padx=12, pady=12)

        right_panel = tk.Frame(workspace, bg="white", relief=tk.SOLID, bd=1, width=300)
        right_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, pady=10)
        right_panel.pack_propagate(False)

        tk.Label(right_panel, text="Cargo Slider", font=("Segoe UI", 11, "bold"), fg="#1E293B", bg="white").pack(anchor="w", padx=16, pady=16)

        slider_box = tk.Frame(right_panel, bg="#F8FAFC", relief=tk.SOLID, bd=1, padx=12, pady=12)
        slider_box.pack(fill=tk.X, padx=16, pady=(0, 16))

        tk.Label(slider_box, text="Cargo Position (Bow -> Stern):", font=("Segoe UI", 9, "bold"), fg="#475569", bg="#F8FAFC").pack(anchor="w", pady=(0, 4))
        tk.Scale(slider_box, from_=-50, to=50, orient=tk.HORIZONTAL, variable=self.cargo_pos, command=lambda _: self._redraw_canvas(), bg="#F8FAFC", font=("Segoe UI", 9)).pack(fill=tk.X)

        self.status_lbl = tk.Label(right_panel, text="Status: Adjust trim.", font=("Segoe UI", 9, "bold"), fg="#3B82F6", bg="white", wraplength=260, justify="left")
        self.status_lbl.pack(anchor="w", padx=16, pady=10)

    def _redraw_canvas(self):
        c = self.canvas
        c.delete("all")

        pos = self.cargo_pos.get()
        tilt = int(pos / 10)

        # Water background
        c.create_rectangle(0, 200, 440, 360, fill="#E0F2FE", outline="")

        # Draw Hull Profile
        c.create_polygon(120, 200 + tilt, 320, 200 - tilt, 290, 240 - tilt, 150, 240 + tilt, fill="#CBD5E1", outline="#475569", width=2)

        if pos < -15:
            self.status_lbl.config(text=f"Cargo Position: {pos} (Bow Heavy)\nBow dipping, propeller near surface.", fg="#F59E0B")
        elif pos > 15:
            self.status_lbl.config(text=f"Cargo Position: {pos} (Stern Heavy)\nStern dipping, rudder deep.", fg="#F59E0B")
        else:
            self.status_lbl.config(text=f"Cargo Position: {pos} (Even Keel)\nOptimal vessel trim achieved.", fg="#10B981")

if __name__ == "__main__":
    SmallBoatTrimExplorer().mainloop()
