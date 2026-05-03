import customtkinter as ctk
import subprocess
import psutil
import threading
import json
import locale
import os

def load_strings(lang_code):
    path = f"D:/Proyectos/Referencia/gemini/charrua-pc-booster/locales/{lang_code}/strings.json"
    if not os.path.exists(path):
        path = "D:/Proyectos/Referencia/gemini/charrua-pc-booster/locales/en/strings.json"
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Detección de idioma
        sys_lang = locale.getdefaultlocale()[0][:2]
        self.strings = load_strings(sys_lang if sys_lang in ['en', 'ja', 'zh'] else 'en')

        self.title(self.strings["title"])
        self.geometry("600x500")
        self.iconbitmap("D:/Proyectos/Referencia/gemini/charrua-pc-booster/icon.ico")
        
        ctk.set_appearance_mode("System")
        ctk.set_default_color_theme("blue") 

        # Selector de idioma
        self.lang_option = ctk.CTkOptionMenu(self, values=["en", "ja", "zh"], command=self.change_lang)
        self.lang_option.pack(pady=5)

        self.tabview = ctk.CTkTabview(self, segmented_button_selected_color="#6495ED")
        self.tabview.pack(fill="both", expand=True, padx=20, pady=20)

        self.tab1 = self.tabview.add(self.strings["tab1"])
        self.tab2 = self.tabview.add(self.strings["tab2"])
        self.tab3 = self.tabview.add(self.strings["tab3"])

        # Modulo Red
        ctk.CTkLabel(self.tab1, text=self.strings["label_net"], font=("Arial", 16, "bold")).pack(pady=10)
        ctk.CTkButton(self.tab1, text=self.strings["btn_net"], fg_color="#FDB913", text_color="black", command=self.flush_dns).pack(pady=5)
        self.net_status = ctk.CTkLabel(self.tab1, text=self.strings["status_net"])
        self.net_status.pack(pady=10)

        # Modulo Mantenimiento
        ctk.CTkLabel(self.tab2, text=self.strings["label_maint"], font=("Arial", 16, "bold")).pack(pady=10)
        ctk.CTkButton(self.tab2, text=self.strings["btn_maint"], fg_color="#6495ED", command=self.run_sfc).pack(pady=5)

        # Modulo Hardware
        ctk.CTkLabel(self.tab3, text=self.strings["label_hw"], font=("Arial", 16, "bold")).pack(pady=10)
        self.cpu_label = ctk.CTkLabel(self.tab3, text=f"{self.strings['cpu']} 0%")
        self.cpu_label.pack()
        self.ram_label = ctk.CTkLabel(self.tab3, text=f"{self.strings['ram']} 0%")
        self.ram_label.pack()
        self.disk_label = ctk.CTkLabel(self.tab3, text=f"{self.strings['disk']} 0%")
        self.disk_label.pack()
        self.update_hw()

        # Footer
        self.footer = ctk.CTkFrame(self, fg_color="transparent")
        self.footer.pack(side="bottom", fill="x", pady=10)
        ctk.CTkLabel(self.footer, text=self.strings["footer"], font=("Arial", 12)).pack()
        self.social_frame = ctk.CTkFrame(self.footer, fg_color="transparent")
        self.social_frame.pack()
        
        ctk.CTkButton(self.social_frame, text="Twitch", width=80, command=lambda: subprocess.Popen(["start", "https://www.twitch.tv/RakkoTech"], shell=True)).pack(side="left", padx=5)
        ctk.CTkButton(self.social_frame, text="Insta", width=80, command=lambda: subprocess.Popen(["start", "https://www.instagram.com/Rakko.Tech"], shell=True)).pack(side="left", padx=5)
        ctk.CTkButton(self.social_frame, text="PayPal", width=80, fg_color="#0070BA", command=lambda: subprocess.Popen(["start", "https://www.paypal.com/paypalme/RamiroSilva1993"], shell=True)).pack(side="left", padx=5)

    def change_lang(self, lang):
        self.strings = load_strings(lang)
        self.title(self.strings["title"])
        # (Nota: Para un cambio completo en caliente se requeriría recrear los widgets, este es un inicio)

    def flush_dns(self):
        subprocess.run(["ipconfig", "/flushdns"], shell=True)
        self.net_status.configure(text="DNS Limpiado")

    def run_sfc(self):
        threading.Thread(target=lambda: subprocess.run(["sfc", "/scannow"], shell=True)).start()

    def update_hw(self):
        cpu = psutil.cpu_percent()
        ram = psutil.virtual_memory().percent
        disk = psutil.disk_usage('C:').percent
        self.cpu_label.configure(text=f"{self.strings['cpu']} {cpu}%")
        self.ram_label.configure(text=f"{self.strings['ram']} {ram}%")
        self.disk_label.configure(text=f"{self.strings['disk']} {disk}%")
        self.after(2000, self.update_hw)

if __name__ == "__main__":
    app = App()
    app.mainloop()
