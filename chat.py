from customtkinter import *
from PIL import Image
from socket import *
import threading

#!!! Ідея 1 - при натисканні на будь-яку частину панелі - вона відкривається

class GlobalWindow(CTk):
    def __init__(self):
        super().__init__()
        self.geometry("400x300")

        self.menu_frame = CTkFrame(self, width = 30, height = 300)
        self.menu_frame.pack_propagate(False)
        self.menu_frame.place(x = 0, y = 0)
        self.menu_frame.bind("<Button-1>", self.open_menu_by_click)

        self.chat_field = CTkTextbox(self, 
                                     font = ("Arial", 14, "bold"),
                                     state = "disabled")
        self.chat_field.place(x = 0, y = 0)
        self.message_entry = CTkEntry(self, 
                                      placeholder_text="Напишіть тут ваше повідомлення:",
                                      height = 40)
        self.message_entry.place(x = 0, y = 0)

        self.message_entry.bind("<Return>", self.send_message)

        self.send_button = CTkButton(self, 
                                     text = ">", 
                                     width = 50,
                                     height = 40,
                                     command = self.send_message)
        self.send_button.place(x = 0, y = 0)


        self.is_show_menu = False
        self.speed_animate_menu = -5
        self.btn = CTkButton(self, text = ">", width = 30, command=self.toggle_show_menu)
        self.btn.place(x = 0, y = 0)

        self.label = None
        self.entry = None

        self.username = "bread pitta"

        try:
            #!!                  ipV4       TCP
            self.sock = socket(AF_INET, SOCK_STREAM)
            self.sock.connect(("2.tcp.eu.ngrok.io", 24644))

           
            self.sock.send(f"{self.username}\n".encode())
            
        except Exception as e:
            self.add_message(f"Помилка підключення до сервера: {e}")

        threading.Thread(target=self.get_message, daemon=True).start()

        self.adaptive_ui()

    def add_message(self, text):
        self.chat_field.configure(state = "normal")
        self.chat_field.insert(END, f"{text}\n")
        self.chat_field.configure(state = "disable")

    def send_message(self, event = None):
        message = self.message_entry.get()
        if message:
            self.add_message(f"{self.username}:{message}\n")
            data = f"{self.username}:{message}\n"
            try:
                self.sock.sendall(data.encode())
            except:
                self.add_message("Повідомлення не надіслано! Виникла помилка!")

        self.message_entry.delete(0, END)

    def get_message(self):
        buffer = "" #!! "Ваня:привіт\nНастя:добре\n"
        while 1:
            try:
                data = self.sock.recv(4096) #! 01000100110010
                if not data:
                    break
                buffer += data.decode() #!! "Юля:привіт!\nВаня:як справи?\n"
                while "\n" in buffer:
                    message, buffer = buffer.split("\n", 1)
                    self.add_message(message)
            except:
                break
        self.sock.close()


    def toggle_show_menu(self):
        if self.is_show_menu:
            self.is_show_menu = False
            self.speed_animate_menu *= -1 # -5 -5 -5
            self.btn.configure(text = ">")
            #self.menu_frame.configure(width = 30)
            self.show_menu()

        else:
            self.is_show_menu = True
            self.btn.configure(text = "<")
            self.speed_animate_menu *= -1 # +5 +5 +5 
            #self.menu_frame.configure(width = 200)
            self.show_menu()
            self.label = CTkLabel(self.menu_frame, text = "Введіть ім'я:")
            self.label.pack(pady = 30)
            self.entry = CTkEntry(self.menu_frame)
            self.entry.pack()
            self.entry.insert(0, self.username)

            self.save_name = CTkButton(self.menu_frame, text = "Зберегти", command = self.save_my_name)
            self.save_name.pack(pady = 10)

    def save_my_name(self):
        new_name = self.entry.get().strip()
        if new_name and new_name != self.username:
            old_name = self.username
            self.username = new_name
            try:
                data =(
                    f"{old_name} змінив ім'я на {self.username}\n"
                )
                self.sock.sendall(data.encode())
            except:
                pass
            
        

    def show_menu(self):
        self.menu_frame.configure(width = self.menu_frame.winfo_width() + self.speed_animate_menu)
        if not self.menu_frame.winfo_width() >= 200 and self.is_show_menu:
            self.after(10, self.show_menu)
        elif self.menu_frame.winfo_width() >= 40  and not self.is_show_menu:
            self.after(10, self.show_menu)
            if self.label and self.entry:
                self.label.destroy()
                self.entry.destroy()
                self.save_name.destroy()
                self.label = None
                self.entry = None

    def open_menu_by_click(self, event):
        self.toggle_show_menu()

    def adaptive_ui(self):
        self.menu_frame.configure(height = self.winfo_height())

        self.chat_field.place(x = self.menu_frame.winfo_width())
        self.chat_field.configure(width = self.winfo_width() - self.menu_frame.winfo_width(),
                                  height = self.winfo_height() - 40)

        self.message_entry.place(x = self.menu_frame.winfo_width(),
                                 y = self.winfo_height() - 40)
        self.message_entry.configure(width = self.winfo_width() - self.menu_frame.winfo_width() - 50)

        self.send_button.place(x = self.winfo_width() - 50, y = self.winfo_height() - 40)

        self.after(50, self.adaptive_ui)



win = GlobalWindow()
win.mainloop()