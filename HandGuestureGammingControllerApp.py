import customtkinter as ctk
import subprocess as s
from The_code import run_hand_tracking
import threading
import Settings_for_key as settings

ctk.set_appearance_mode("dark")       
ctk.set_default_color_theme("dark-blue")


class DarkLightDemo(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Gamming controller")
        self.geometry("460x520")           
        self.resizable(False, False)

        # ─── Main container frame (centered content) ───────────────
        container = ctk.CTkFrame(self, fg_color="transparent")
        container.place(relx=0.5, rely=0.5, anchor="center")

        # ─── Title / description (two lines like in the image) ──────
        label = ctk.CTkLabel(
            container,
            text="Dark & Light Mode\nToggle Button",
            font=ctk.CTkFont(family="Segoe UI", size=18, weight="bold"),
            text_color="#d0d0d0",
            justify="left"
        )
        label.pack(pady=(40, 20), padx=40, anchor="w")

        # ─── The actual toggle switch ───────────────────────────────
        self.switch_var = ctk.StringVar(value="off")

        self.switch = ctk.CTkSwitch(
            container,
            text="",
            variable=self.switch_var,
            onvalue="on",
            offvalue="off",
            command=self.toggle_mode,
            width=58,
            height=30,
            corner_radius=999,
            border_width=0,
            fg_color="#3a3a3a",                   
            progress_color="#5e5ce6",              
            button_color="#ffffff",
            button_hover_color="#e0e0e0",
        )
        self.switch.pack(pady=(0, 30))

        # Initial moon icon (meaning: tap to enable dark mode)
        self.switch.configure(text="☾", text_color="#111111")

        # ─── START TASK BUTTON ──────────────────────────────────────
        self.start_button = ctk.CTkButton(
            container,
            text="Start Task",
            font=ctk.CTkFont(size=16, weight="bold"),
            width=220,
            height=48,
            corner_radius=12,
            fg_color="#5e5ce6",               
            hover_color="#4a49c0",
            text_color="#ffffff",
            command=self.on_start_task
        )
        self.start_button.pack(pady=10)

        # ─── SETTINGS BUTTON ────────────────────────────────────────
        self.settings_button = ctk.CTkButton(
            self,                                
            text="⚙ Settings",                  
            width=100,
            height=32,
            fg_color="transparent",              
            border_width=1,
            border_color="#5e5ce6",
            hover_color=("#dbdbdb", "#2b2b2b"),  
            command=self.open_settings           
        )

        # Place it at the bottom right with a bit of padding
        self.settings_button.place(relx=0.97, rely=0.95, anchor="se")

    def toggle_mode(self):
        current = self.switch_var.get()

        if current == "on":
            # switched TO on → LIGHT mode → show moon (tap again → dark)
            ctk.set_appearance_mode("light")
            self.switch.configure(text="☾", text_color="#111111")
            self.switch.configure(fg_color="#d0d0d0")  # lighter track in light mode
            self.start_button.configure(fg_color="#007aff", hover_color="#0062cc")  
        else:
            # switched TO off → DARK mode
            ctk.set_appearance_mode("dark")
            self.switch.configure(text="", text_color="transparent")
            self.switch.configure(fg_color="#3a3a3a")
            self.start_button.configure(fg_color="#5e5ce6", hover_color="#4a49c0")  

    def on_start_task(self):
            try: 
                threading.Thread(target=run_hand_tracking, daemon=True).start()
            except Exception as e:
                ctk.CTkLabel(self,text=f" Could not start {str(e)}",text_color="red").pack(pady=10)
    def open_settings(self):
        try:
            # threading.Thread(target=settings.Call_class_Settings,daemon=True).start()
            settings.Call_class_Settings()
        except Exception as e:
            ctk.CTkLabel(self,text=f" Could not sart __SETTINGS__{str(e)}",text_color="red").pack(pady=10)


if __name__ == "__main__":
    app = DarkLightDemo()
    app.mainloop()