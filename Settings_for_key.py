from The_code import Update_keys
from The_code import run_hand_tracking
import threading
import customtkinter as ctk


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

class DarkLightDemo(ctk.CTkToplevel):
    def __init__(self):
        super().__init__()
        self.title("Settings - Update Keys")
        self.geometry("460x520") 
        self.resizable(False, False)

        container = ctk.CTkFrame(self, fg_color="transparent")
        container.place(relx=0.5, rely=0.5, anchor="center")

        self.entries = {}
        row_names = ["Key 1", "Key 2", "Key 3", "Key 4", "Key 5"]

        for i, name in enumerate(row_names):
            label = ctk.CTkLabel(
                container, 
                text=f"{name}:", 
                font=ctk.CTkFont(size=14, weight="bold")
            )
            label.grid(row=i, column=0, padx=10, pady=12, sticky="w")

            entry = ctk.CTkEntry(
                container, 
                width=220, 
                placeholder_text=f"Enter value for {name}..."
            )
            entry.grid(row=i, column=1, padx=10, pady=12)
            self.entries[name] = entry

        self.save_button = ctk.CTkButton(
            container,
            text="Update Keys",
            font=ctk.CTkFont(size=15, weight="bold"),
            width=200,
            height=40,
            command=self.save_data,
            fg_color="#5e5ce6",
            hover_color="#4a49c0"
        )
        self.save_button.grid(row=5, column=0, columnspan=2, pady=30)

    def save_data(self):
        # 1. Get the values from the boxes
        k1 = self.entries["Key 1"].get()
        k2 = self.entries["Key 2"].get()
        k3 = self.entries["Key 3"].get()
        k4 = self.entries["Key 4"].get()
        k5 = self.entries["Key 5"].get()

        try:
            print("Starting update thread...")
            # FIXED: We pass the function NAME to target, and the variables to 'args'
            t1 = threading.Thread(
                target=Update_keys, 
                args=(k1, k2, k3, k4, k5), 
                daemon=True
            )
            t1.start()
            
            print("Updating keys and starting tracking...")
            
            # FIXED: Running the tracking in its own thread so GUI stays alive
            t2 = threading.Thread(target=run_hand_tracking, daemon=True)
            t2.start()
            
            # Optional: Close settings window after update
            # self.destroy() 

        except Exception as e:
            print(f"Error: {e}")
if __name__ == "__main__":
    app = DarkLightDemo()
    app.mainloop()

def Call_class_Settings():
    setting_app=DarkLightDemo()