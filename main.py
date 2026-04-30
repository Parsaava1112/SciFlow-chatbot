# chatbot.py
# وارد کردن ماژول دیتابیس برای ساخت دیتابیس
from database import DatabaseManager
# برای رابط کاربری
import tkinter as tk
from tkinter import scrolledtext, simpledialog, messagebox

# کلاس اصلی برنامه
class ScienceChatbot:
    def __init__(self):
        self.db = DatabaseManager()
        self.current_user = None
        self.root = None
    
    def start_gui(self):
        """راه‌اندازی رابط کاربری"""
        self.root = tk.Tk()
        self.root.title("چت بات علوم تجربی")
        self.root.geometry("600x700")
        self.root.configure(bg="#0f172a")
        
        self._setup_styles()
        self._show_login_screen()
        self.root.mainloop()
    
    def _setup_styles(self):
        """تنظیم استایل‌های برنامه"""
        self.styles = {
            'bg_primary': '#0f172a',
            'bg_secondary': '#1f2937',
            'bg_chat': '#111827',
            'text_primary': '#e5e7eb',
            'text_user': '#22c55e',
            'text_bot': '#38bdf8',
            'accent_green': '#22c55e',
            'accent_blue': '#3b82f6',
            'font': ('Tahoma', 12)
        }
    
    def _show_login_screen(self):
        """نمایش صفحه ورود/ثبت نام"""
        # فریم اصلی
        login_frame = tk.Frame(self.root, bg=self.styles['bg_primary'])
        login_frame.pack(pady=50, padx=20, fill=tk.BOTH,expand=True)
    # عنوان
        title = tk.Label(
            login_frame,
            text="چت بات علوم تجربی",
            font=("Tahoma", 20, "bold"),
            fg=self.styles['text_bot'],
            bg=self.styles['bg_primary']
        )
        title.pack(pady=20)

        # ورودی نام کاربری
        tk.Label(
            login_frame,
            text="نام کاربری:",
            font=self.styles['font'],
            fg=self.styles['text_primary'],
            bg=self.styles['bg_primary']
        ).pack(pady=(20, 5))
    
        self.username_entry = tk.Entry(
            login_frame,
            font=self.styles['font'],
            bg=self.styles['bg_secondary'],
            fg=self.styles['text_primary'],
            insertbackground="white"
        )
        self.username_entry.pack(pady=5, ipadx=10, ipady=5, fill=tk.X)

        # ورودی رمز عبور
        tk.Label(
            login_frame,
            text="رمز عبور:",
            font=self.styles['font'],
            fg=self.styles['text_primary'],
            bg=self.styles['bg_primary']
        ).pack(pady=(10, 5))
    
        self.password_entry = tk.Entry(
            login_frame,
            font=self.styles['font'],
            bg=self.styles['bg_secondary'],
            fg=self.styles['text_primary'],
            insertbackground="white",
            show="*"
        )
        self.password_entry.pack(pady=5, ipadx=10, ipady=5, fill=tk.X)

        # دکمه‌ها
        btn_frame = tk.Frame(login_frame, bg=self.styles['bg_primary'])
        btn_frame.pack(pady=20)

        tk.Button(
            btn_frame,
            text="ورود",
            font=("Tahoma", 12, "bold"),
            bg=self.styles['accent_green'],
            fg="white",
            command=self._login,
            width=10
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            btn_frame,
            text="ثبت نام",
            font=("Tahoma", 12, "bold"),
            bg=self.styles['accent_blue'],
            fg="white",
            command=self._register,
            width=10
        ).pack(side=tk.LEFT, padx=5)

        # نمایش سوالات پرتکرار
        self._show_popular_questions(login_frame)

    def _show_popular_questions(self, parent):
        """نمایش سوالات پرتکرار"""
        popular = self.db.get_popular_questions(3)
        if popular:
            tk.Label(
                parent,
                text="سوالات پرتکرار:",
                font=("Tahoma", 11, "bold"),
                fg=self.styles['text_primary'],
                bg=self.styles['bg_primary']
            ).pack(pady=(20, 5))

            for i, question in enumerate(popular, 1):
                tk.Label(
                    parent,
                    text=f"{i}. {question}",
                    font=("Tahoma", 10),
                    fg="#94a3b8",
                    bg=self.styles['bg_primary'],
                    wraplength=400,
                    justify=tk.RIGHT
                ).pack(pady=2)

    def _login(self):
        """ورود کاربر"""
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
    
        if not username or not password:
            messagebox.showerror("خطا", "لطفاً نام کاربری و رمز عبور را وارد کنید")
            return
    
        if self.db.authenticate_user(username, password):
            self.current_user = username
            self._show_chat_interface()
        else:
            messagebox.showerror("خطا", "نام کاربری یا رمز عبور اشتباه است")

    def _register(self):
        """ثبت نام کاربر جدید"""
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
    
        if not username or not password:
            messagebox.showerror("خطا", "لطفاً نام کاربری و رمز عبور را وارد کنید")
            return
    
        success, message = self.db.register_user(username, password)
        if success:
            messagebox.showinfo("موفق", message)
        else:
            messagebox.showerror("خطا", message)

    def _show_chat_interface(self):
        """نمایش رابط چت"""
        # پاک کردن فریم‌های قبلی
        for widget in self.root.winfo_children():
            widget.destroy()
    
        # فریم اصلی
        main_frame = tk.Frame(self.root, bg=self.styles['bg_primary'])
        main_frame.pack(fill=tk.BOTH, expand=True)
    
        # هدر
        header = tk.Frame(main_frame, bg=self.styles['bg_secondary'])
        header.pack(fill=tk.X, padx=10, pady=5)
    
        tk.Label(
            header,
            text=f"کاربر: {self.current_user}",
            font=("Tahoma", 12, "bold"),
            fg=self.styles['text_primary'],
            bg=self.styles['bg_secondary']
        ).pack(side=tk.RIGHT, padx=10)
    
        tk.Button(
            header,
            text="خروج",
            font=("Tahoma", 10),
            bg="#ef4444",
            fg="white",
            command=self._logout
        ).pack(side=tk.LEFT, padx=10)
    
        # ناحیه چت
        self.chat_box = scrolledtext.ScrolledText(
            main_frame,
            wrap=tk.WORD,
            font=self.styles['font'],
            bg=self.styles['bg_chat'],
            fg=self.styles['text_primary'],
            insertbackground="white",
            state=tk.DISABLED
        )
        self.chat_box.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
    
        # تنظیم تگ‌ها برای رنگ‌بندی
        self.chat_box.tag_config("user", foreground=self.styles['text_user'], font=("Tahoma", 12, "bold"))
        self.chat_box.tag_config("bot", foreground=self.styles['text_bot'], font=("Tahoma", 12))
        self.chat_box.tag_config("system", foreground="#f59e0b", font=("Tahoma", 10, "italic"))
    
        # ناحیه ورود
        input_frame = tk.Frame(main_frame, bg=self.styles['bg_primary'])
        input_frame.pack(fill=tk.X, padx=10, pady=10)
    
        self.message_entry = tk.Entry(
            input_frame,
            font=self.styles['font'],
            bg=self.styles['bg_secondary'],
            fg=self.styles['text_primary'],
            insertbackground="white"
        )
        self.message_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10), ipady=6)
        self.message_entry.bind("<Return>", lambda e: self._send_message())
        self.message_entry.focus()
    
        # دکمه‌ها
        btn_frame = tk.Frame(input_frame, bg=self.styles['bg_primary'])
        btn_frame.pack(side=tk.RIGHT)
    
        tk.Button(
            btn_frame,
            text="📤",
            font=("Tahoma", 14),
            bg=self.styles['accent_green'],
            fg="white",
            command=self._send_message,
            width=3
        ).pack(side=tk.LEFT, padx=2)
    
        tk.Button(
            btn_frame,
            text="📜",
            font=("Tahoma", 14),
            bg=self.styles['accent_blue'],
            fg="white",
            command=self._show_history,
            width=3
        ).pack(side=tk.LEFT, padx=2)
    
        tk.Button(
            btn_frame,
            text="❓",
            font=("Tahoma", 14),
            bg="#8b5cf6",
            fg="white",
            command=self._show_help,
            width=3
        ).pack(side=tk.LEFT, padx=2)

    def _display_message(self, sender, message, tag=None):
        """نمایش پیام در چت باکس"""
        self.chat_box.config(state=tk.NORMAL)

        if tag:
            self.chat_box.insert(tk.END, f"{message}\n\n", tag)
        else:
            if sender == "user":
                self.chat_box.insert(tk.END, f"شما: {message}\n\n", "user")
            else: 
                self.chat_box.insert(tk.END, f"بات: {message}\n\n", "bot")
                self.chat_box.config(state=tk.DISABLED)
                self.chat_box.yview(tk.END)

    def _type_message(self, sender, message, index=0):
        """نمایش تدریجی (تایپ شدن) پیام در چت باکس"""
        self.chat_box.config(state=tk.NORMAL)
        if sender == "bot":
            prefix = "بات: "
        else:
            prefix = "شما: "

        if index < len(message):
            # اضافه کردن کاراکتر بعدی
            self.chat_box.insert(tk.END, message[index])
            # اسکرول به انتها
            self.chat_box.yview(tk.END)
            # فراخوانی مجدد برای کاراکتر بعدی با تاخیر کم (5 میلی ثانیه)
            self.root.after(5, self._type_message, sender, message, index + 1)
        else:
            # پایان تایپ، اضافه کردن خط جدید و غیرفعال کردن باکس
            self.chat_box.insert(tk.END, "\n\n")
            self.chat_box.config(state=tk.DISABLED)
            self.chat_box.yview(tk.END)

    def _process_message(self, user_text):
        """پردازش پیام کاربر"""
        # نمایش پیام کاربر
        self._display_message("user", user_text)

        # جستجوی پاسخ
        answer = self.db.smart_search(user_text)

        if answer is None:
            # اگر پاسخ پیدا نشد، از کاربر یاد بگیر
            self.root.after(0, self._learn_new_answer, user_text)
        else:
            # نمایش پاسخ بات به صورت تدریجی
            # ابتدا یک پیام موقت خالی برای بات اضافه می‌کنیم تا نمایش تدریجی شروع شود
            self.chat_box.config(state=tk.NORMAL)
            self.chat_box.insert(tk.END, "بات: ", "bot")
            self.chat_box.config(state=tk.DISABLED)
            self.chat_box.yview(tk.END)

            # شروع نمایش تدریجی پاسخ
            self.root.after(100, self._type_message, "bot", answer) # تاخیر اولیه کمی بیشتر
            # ذخیره تاریخچه بعد از نمایش کامل پاسخ
            self.db.add_chat_history(self.current_user, user_text, answer)


    def _learn_new_answer(self, user_text):
        """یادگیری پاسخ جدید"""
        new_answer = simpledialog.askstring(
            "یادگیری",
            f"من جواب این سوال را نمی‌دانم:\n\n\"{user_text}\"\n\nلطفاً پاسخ صحیح را وارد کنید:",
            parent=self.root
        )

        if new_answer and new_answer.strip():
            answer = new_answer.strip()
            self.db.add_qa(user_text, answer)
            self.db.add_chat_history(self.current_user, user_text, answer)
            # نمایش پاسخ یادگرفته شده توسط بات به صورت تدریجی
            self.chat_box.config(state=tk.NORMAL)
            self.chat_box.insert(tk.END, "بات: ", "bot")
            self.chat_box.config(state=tk.DISABLED)
            self.chat_box.yview(tk.END)
            self.root.after(100, self._type_message, "bot", "ممنون! پاسخ جدید را یاد گرفتم. 😊")
        else:
            # نمایش پیام عدم پاسخ به صورت تدریجی
            self.chat_box.config(state=tk.NORMAL)
            self.chat_box.insert(tk.END, "بات: ", "bot")
            self.chat_box.config(state=tk.DISABLED)
            self.chat_box.yview(tk.END)
            self.root.after(100, self._type_message, "bot", "متأسفم، فعلاً پاسخی برای این سوال ندارم. 🤔")

    def _show_history(self):
        """نمایش تاریخچه گفتگو"""
        self.chat_box.config(state=tk.NORMAL)
        self.chat_box.delete(1.0, tk.END)

        history = self.db.get_user_history(self.current_user)

        if not history:
            self._display_message("system", "هیچ تاریخچه‌ای یافت نشد.")
            return

        # نمایش پیام سیستم برای عنوان تاریخچه
        self.chat_box.insert(tk.END, "تاریخچه گفتگو: \n\n", "system")

        # نمایش تاریخچه از قدیم به جدید
        for question, answer, timestamp in reversed(history):
            self._display_message("user", question) # نمایش پیام کاربر
            self._display_message("bot", answer)   # نمایش پیام بات (به صورت یکجا برای تاریخچه)
            self.chat_box.insert(tk.END, f"⏰ {timestamp}\n{'─'*50}\n\n", "system")

        self.chat_box.config(state=tk.DISABLED)
        self.chat_box.yview(tk.END)



    # برای اجرای اولیه یا اتصال به دکمه ارسال
    def _send_message(self):
        user_text = self.message_entry.get().strip()
        if not user_text:
            return
        self._process_message(user_text)
        self.message_entry.delete(0, tk.END)

    def _show_help(self):
        """نمایش راهنما"""
        # ایجاد پنجره راهنما
        help_window = tk.Toplevel(self.root)
        help_window.title("راهنما")
        help_window.geometry("500x400")
        help_window.configure(bg=self.styles['bg_primary'])
        
        help_text = """
# راهنمای کار با هوش مصنوعی

۱. معرفی چت‌بات sciflow

به بخش راهنمای چت‌بات sciflow خوش آمدید. این سامانه هوشمند با هدف ارائه‌ی پاسخ‌ به سوالات علوم تجربی دانش آموزان در هر پایه و در همه زمینه های علوم تجربی طراحی شده است. 

چت‌بات به صورت تعاملی عمل می‌کند و تلاش دارد تا با درک دقیق سوال شما، مناسب‌ترین راه‌حل را ارائه دهد.

۲. نحوه‌ی کار با چت‌بات

برای استفاده از چت‌بات کافی است پرسش یا سوال مد نظر خود را به صورت واضح در بخش گفت‌وگو وارد کنید.

این سامانه قادر است:

به سؤالات مفهومی و اطلاعاتی پاسخ دهد
مسائل تحلیلی یا محاسباتی را بررسی نماید
چت‌بات پس از دریافت پیام شما، آن را پردازش کرده و در کوتاه‌ترین زمان پاسخ مناسب را ارائه می‌دهد.

۳. چگونه یک پرامپت مؤثر بنویسیم؟

برای رسیدن به بهترین نتیجه، پرامپت باید شفاف، کامل و دارای هدف مشخص باشد. چند نکته‌ی مهم:

سوال خود را مشخص کنید.

مثال: “قانون دوم نیوتون چیست؟”

انتظارات خود را دقیق بیان کنید.

مثال: “سلول های بنیادی دقیقا چی هستند؟”

"""

    
        text_widget = scrolledtext.ScrolledText(
            help_window,
            wrap=tk.WORD,
            font=("Tahoma", 11),
            bg=self.styles['bg_chat'],
            fg=self.styles['text_primary']
        )
        text_widget.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # --- قسمت مهم برای راست‌چین کردن ---

        # 1. تعریف تگ برای راست‌چین کردن
        text_widget.tag_configure("right_align", justify='right')

        # 2. درج متن
        text_widget.insert(tk.END, help_text)

        text_widget.tag_add("right_align", "1.0", "end-1c")

        # --------------------------------------

        text_widget.config(state=tk.DISABLED)
    
        tk.Button(
            help_window,
            text="بستن",
            font=("Tahoma", 12, "bold"),
            bg=self.styles['accent_blue'],
            fg="white",
            command=help_window.destroy
        ).pack(pady=10)

    def _logout(self):
            """خروج از حساب کاربری"""
            self.current_user = None
            for widget in self.root.winfo_children():
                widget.destroy()
            self._show_login_screen()

    def cleanup(self):
            """تمیزکاری و بستن منابع"""
            self.db.close()

def main():
    try:
        chatbot = ScienceChatbot()
        chatbot.start_gui()
    except Exception as e:
        messagebox.showerror("خطا", f"خطایی رخ داد: {str(e)}")
    finally:
        if 'chatbot' in locals():
            chatbot.cleanup()

if __name__ == "__main__":
    main()