import tkinter as tk
from tkinter import ttk, messagebox
import time
import threading
from datetime import datetime
import math
import random
import sys

class ServerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Terminal - Secure Server Protocol")
        self.root.geometry("850x650")
        self.root.configure(bg="#000000")
        
        self.font_main = ("Consolas", 12, "bold")
        self.font_title = ("Consolas", 18, "bold")
        self.font_small = ("Consolas", 10)
        
        self.fg_color = "#00ff00"
        self.bg_color = "#050505"
        
        # Main Container
        self.container = tk.Frame(self.root, bg=self.bg_color)
        self.container.pack(expand=True, fill="both", padx=20, pady=20)
        
        self.setup_login_screen()

    def clear_container(self):
        for widget in self.container.winfo_children():
            widget.destroy()

    def setup_login_screen(self):
        self.clear_container()
        
        # Matrix random text background for login
        self.bg_canvas = tk.Canvas(self.container, width=800, height=200, bg=self.bg_color, highlightthickness=0)
        self.bg_canvas.pack(pady=10)
        self.matrix_drops = []
        self.animate_matrix_bg()

        lbl_title = tk.Label(self.container, text="[ SECURE SERVER AUTHENTICATION ]", font=self.font_title, fg=self.fg_color, bg=self.bg_color)
        lbl_title.pack(pady=10)
        
        frame_inputs = tk.Frame(self.container, bg=self.bg_color, highlightbackground="#00aa00", highlightthickness=1)
        frame_inputs.pack(pady=20, padx=50, ipadx=20, ipady=20)
        
        lbl_user = tk.Label(frame_inputs, text="USER NAME:", font=self.font_main, fg=self.fg_color, bg=self.bg_color)
        lbl_user.grid(row=0, column=0, padx=10, pady=15, sticky="e")
        self.entry_user = tk.Entry(frame_inputs, font=self.font_main, bg="#0a0a0a", fg=self.fg_color, insertbackground=self.fg_color, relief="solid", highlightbackground=self.fg_color, highlightcolor=self.fg_color, highlightthickness=1)
        self.entry_user.grid(row=0, column=1, padx=10, pady=15)
        
        lbl_email = tk.Label(frame_inputs, text="GMAIL:", font=self.font_main, fg=self.fg_color, bg=self.bg_color)
        lbl_email.grid(row=1, column=0, padx=10, pady=15, sticky="e")
        self.entry_email = tk.Entry(frame_inputs, font=self.font_main, bg="#0a0a0a", fg=self.fg_color, insertbackground=self.fg_color, relief="solid", highlightbackground=self.fg_color, highlightcolor=self.fg_color, highlightthickness=1)
        self.entry_email.grid(row=1, column=1, padx=10, pady=15)
        
        btn_start = tk.Button(self.container, text="INITIATE CONNECTION", font=self.font_main, bg="#003300", fg=self.fg_color, 
                              activebackground="#00aa00", activeforeground="#ffffff", relief="ridge", borderwidth=3, command=self.start_authentication, cursor="hand2")
        btn_start.pack(pady=30, ipadx=10, ipady=5)
        
        self.lbl_status = tk.Label(self.container, text="(Waiting for user input)", font=self.font_small, fg="#00aa00", bg=self.bg_color)
        self.lbl_status.pack()

    def animate_matrix_bg(self):
        if not hasattr(self, 'bg_canvas') or not self.bg_canvas.winfo_exists():
            return
            
        c = self.bg_canvas
        c.delete("all")
        
        if len(self.matrix_drops) < 40:
            if random.random() < 0.5:
                x = random.randint(0, 80) * 10
                self.matrix_drops.append({'x': x, 'y': 0, 'speed': random.randint(5, 15)})
                
        new_drops = []
        for drop in self.matrix_drops:
            drop['y'] += drop['speed']
            char = chr(random.randint(33, 126))
            c.create_text(drop['x'], drop['y'], text=char, fill="#005500", font=("Consolas", 10))
            if drop['y'] < 200:
                new_drops.append(drop)
        self.matrix_drops = new_drops
        
        self.root.after(50, self.animate_matrix_bg)

    def start_authentication(self):
        user = self.entry_user.get()
        email = self.entry_email.get()
        if not user or not email:
            self.lbl_status.config(text="[!] ACCESS DENIED: FIELDS CANNOT BE EMPTY", fg="#ff0000")
            return
            
        self.user = user
        self.email = email
        self.lbl_status.config(text="> Authenticating credentials...", fg=self.fg_color)
        self.root.after(1000, self.setup_scanning_screen)

    def setup_scanning_screen(self):
        self.clear_container()
        
        self.lbl_title = tk.Label(self.container, text=f"AUTH OK: {self.user} | PHASE 1: SYSTEM SCANNING", font=self.font_title, fg=self.fg_color, bg=self.bg_color)
        self.lbl_title.pack(pady=10)
        
        # Scanner animation canvas
        self.scan_canvas = tk.Canvas(self.container, width=700, height=80, bg="#000000", highlightthickness=1, highlightbackground="#00aa00")
        self.scan_canvas.pack(pady=10)
        
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(self.container, orient="horizontal", length=700, mode="determinate", variable=self.progress_var)
        self.progress_bar.pack(pady=10)
        
        self.lbl_progress = tk.Label(self.container, text="0.00% - Scanning network nodes...", font=("Consolas", 14, "bold"), fg=self.fg_color, bg=self.bg_color)
        self.lbl_progress.pack(pady=10)
        
        # Log frame
        log_frame = tk.Frame(self.container, bg=self.bg_color, highlightbackground="#00aa00", highlightthickness=1)
        log_frame.pack(pady=10, fill="both", expand=True)
        
        self.log_text = tk.Text(log_frame, bg="#050505", fg="#00aa00", font=self.font_small, state="disabled", relief="flat")
        self.log_text.pack(fill="both", expand=True, padx=5, pady=5)
        
        # Start Scanner
        self.scan_offset = 0
        self.animate_scanner()
        threading.Thread(target=self.run_scanning, daemon=True).start()

    def animate_scanner(self):
        if not hasattr(self, 'scan_canvas') or not self.scan_canvas.winfo_exists():
            return
        
        c = self.scan_canvas
        c.delete("all")
        width = 700
        height = 80
        
        self.scan_offset = (self.scan_offset + 12) % width
        
        for i in range(0, width, 20):
            c.create_line(i, 0, i, height, fill="#002200")
        for i in range(0, height, 20):
            c.create_line(0, i, width, i, fill="#002200")
            
        # Draw sweeping scanner bar
        c.create_rectangle(self.scan_offset-30, 0, self.scan_offset, height, fill="#004400", outline="")
        c.create_line(self.scan_offset, 0, self.scan_offset, height, fill="#00ff00", width=4)
        
        self.root.after(40, self.animate_scanner)


    def add_log(self, text, color="#00aa00"):
        def _add():
            if not hasattr(self, 'log_text') or not self.log_text.winfo_exists():
                return
            timestamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]
            self.log_text.config(state="normal")
            tag_name = color.replace("#", "")
            self.log_text.tag_configure(tag_name, foreground=color)
            self.log_text.insert(tk.END, f"[{timestamp}] {text}\n", tag_name)
            self.log_text.see(tk.END)
            self.log_text.config(state="disabled")
        self.root.after(0, _add)

    def run_scanning(self):
        self.add_log("Initializing deep scan protocol...")
        time.sleep(1)
        self.add_log(f"Configuring tunnel for {self.email}...", color="#00ffff")
        
        # Scanning duration (10 minutes)
        total_scan_seconds = 600
        
        for i in range(total_scan_seconds):
            time.sleep(1) # Wait 1 Real Second for GUI updates
            progress_pct = (i + 1) / total_scan_seconds * 100
            
            # Print fake rapid matrix logs
            for _ in range(random.randint(1, 4)):
                hex_addr = f"0x{random.randint(0x1000, 0xFFFF):04X}"
                status = random.choice(["OK", "OK", "OK", "BYPASSED", "SECURED"])
                self.add_log(f"Scanning sector {hex_addr}... {status}")
                
            if i % 60 == 0 and i > 0:
                minute = i // 60
                self.add_log(f">>> {minute}/10 MINUTE(S) SCANNING COMPLETED <<<", color="#ffff00")
                
            def update_ui(pct=progress_pct, rem=(total_scan_seconds - (i+1))):
                if hasattr(self, 'progress_var'):
                    self.progress_var.set(pct)
                    self.lbl_progress.config(text=f"{pct:.2f}% | SCANNING | Time remaining: {rem}s")
                
            self.root.after(0, update_ui)
            
        self.add_log("SCAN COMPLETE. SYSTEM SECURE.", color="#00ff00")
        self.root.after(0, lambda: self.lbl_progress.config(text="100.00% - SCAN COMPLETE"))
        time.sleep(2)
        self.root.after(0, self.setup_connecting_screen)

    def setup_connecting_screen(self):
        self.clear_container()
        
        lbl_title = tk.Label(self.container, text="[ PHASE 2: SECURE CONNECTION ESTABLISHED ]", font=self.font_title, fg="#00ffff", bg=self.bg_color)
        lbl_title.pack(pady=10)
        
        # Warning flash box
        warning_frame = tk.Frame(self.container, bg="#330000", bd=3, relief="ridge")
        warning_frame.pack(pady=10, fill="x", padx=30)
        
        self.lbl_warning = tk.Label(warning_frame, text="WARNING: SERVER WILL RUN FOR 20 HOURS.\nDO NOT TURN OFF YOUR PC AND KEEP IT RUNNING ON YOUR COMPUTER.", 
                                    font=("Consolas", 15, "bold"), fg="#ff0000", bg="#330000")
        self.lbl_warning.pack(pady=15, padx=10)
        
        self.lbl_conn_status = tk.Label(self.container, text="UPLINK: ACTIVE | TUNNEL: ENCRYPTED", font=("Consolas", 16, "bold"), fg="#00ffff", bg=self.bg_color)
        self.lbl_conn_status.pack(pady=10)
        
        # Radar Animation canvas
        self.radar_canvas = tk.Canvas(self.container, width=260, height=260, bg="#020202", highlightthickness=2, highlightbackground="#00ffff")
        self.radar_canvas.pack(pady=10)
        
        # Connecting log frame
        log_frame = tk.Frame(self.container, bg=self.bg_color, highlightbackground="#005555", highlightthickness=1)
        log_frame.pack(pady=10, fill="both", expand=True)
        self.log_text = tk.Text(log_frame, bg="#020202", fg="#00ffff", font=self.font_small, state="disabled", relief="flat")
        self.log_text.pack(fill="both", expand=True, padx=10, pady=5)
        
        self.flash_warning()
        self.radar_angle = 0
        self.animate_radar()
        threading.Thread(target=self.run_connecting, daemon=True).start()

    def flash_warning(self):
        if not hasattr(self, 'lbl_warning') or not self.lbl_warning.winfo_exists():
            return
        current_bg = self.lbl_warning.master.cget("bg")
        if current_bg == "#330000":
            next_bg = "#550000"
            next_fg = "#ffff00"
        else:
            next_bg = "#330000"
            next_fg = "#ff0000"
            
        self.lbl_warning.master.config(bg=next_bg)
        self.lbl_warning.config(bg=next_bg, fg=next_fg)
        self.root.after(600, self.flash_warning)

    def animate_radar(self):
        if not hasattr(self, 'radar_canvas') or not self.radar_canvas.winfo_exists():
            return
        
        c = self.radar_canvas
        c.delete("all")
        cx, cy = 130, 130
        max_r = 120
        
        for r in range(30, max_r+1, 30):
            c.create_oval(cx-r, cy-r, cx+r, cy+r, outline="#004444")
            
        c.create_line(cx, cy-max_r, cx, cy+max_r, fill="#004444")
        c.create_line(cx-max_r, cy, cx+max_r, cy, fill="#004444")
        
        self.radar_angle = (self.radar_angle + 4) % 360
        rad = math.radians(self.radar_angle)
        
        cone_pts = [cx, cy]
        for a in range(self.radar_angle - 25, self.radar_angle + 1):
            rad_a = math.radians(a)
            cone_pts.append(cx + max_r * math.cos(rad_a))
            cone_pts.append(cy + max_r * math.sin(rad_a))
            
        c.create_polygon(cone_pts, fill="#003333", outline="")
        end_x = cx + max_r * math.cos(rad)
        end_y = cy + max_r * math.sin(rad)
        c.create_line(cx, cy, end_x, end_y, fill="#00ffff", width=2)
        
        # Add random blips
        if random.random() < 0.1:
            if not hasattr(self, 'blips'): self.blips = []
            self.blips.append({'r': random.randint(20, max_r-10), 'a': random.randint(0, 360), 'life': 255})
            
        if hasattr(self, 'blips'):
            new_blips = []
            for b in self.blips:
                b['life'] -= 6
                if b['life'] > 0:
                    bx = cx + b['r'] * math.cos(math.radians(b['a']))
                    by = cy + b['r'] * math.sin(math.radians(b['a']))
                    color = f"#{b['life']:02x}ffff" if b['life'] > 120 else f"#00{b['life']:02x}{b['life']:02x}"
                    c.create_oval(bx-3, by-3, bx+3, by+3, fill=color, outline="")
                    new_blips.append(b)
            self.blips = new_blips
            
        self.root.after(40, self.animate_radar)

    def run_connecting(self):
        self.add_log("Handshake initiated... ACK received.", color="#00ff00")
        time.sleep(1)
        self.add_log("System integrated. Data stream normalized.")
        
        total_conn_seconds = 12 * 3600
        
        for i in range(total_conn_seconds):
            time.sleep(1)
            
            if random.random() < 0.15:
                self.add_log(f"Transmitting {random.randint(10, 500)}kb payload... Verifying")
                
            if i % 60 == 0:
                uptime_m = (i // 60) % 60
                uptime_h = i // 3600
                self.add_log(f"--- SERVER HEARTBEAT. UPTIME: {uptime_h}h {uptime_m}m ---", color="#ffffff")
                
        self.add_log("12-HOUR CONNECTION PHASE COMPLETED.", color="#00ff00")
        self.add_log("Shifting to background routine for remaining 8 hours...", color="#ffff00")
        
        # 8 hours remaining for 20 total
        for i in range(8 * 3600):
            time.sleep(1)
            if i % 3600 == 0:
                self.add_log(f"--- BACKGROUND HEARTBEAT. {8 - i//3600}h REMAINING ---", color="#aaaaaa")

if __name__ == "__main__":
    try:
        root = tk.Tk()
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("horizontal.TProgressbar", thickness=30, background='#00ff00', troughcolor='#111111', bordercolor='#00aa00', lightcolor='#00ff00', darkcolor='#00aa00')
        
        app = ServerApp(root)
        
        def on_closing():
            if messagebox.askokcancel("SYSTEM HALT", "Are you sure you want to terminate?\nThis will disconnect the secure server."):
                root.destroy()
                sys.exit(0)
                
        root.protocol("WM_DELETE_WINDOW", on_closing)
        root.mainloop()
    except Exception as e:
        print(f"Error starting Graphical Interface: {e}")
