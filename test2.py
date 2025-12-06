import re
import sys
import argparse
import tkinter as tk
from tkinter import ttk, messagebox

# Bắt email cơ bản
EMAIL_RE = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')

def convert_block(text: str, target_domain: str) -> str:
    """
    Tìm TẤT CẢ email trong text và đổi domain của MỌI email sang target_domain.
    Giữ nguyên local-part (phần trước @). Kết quả: mỗi email một dòng.
    """
    target_domain = target_domain.strip().lstrip('@').lower()
    if not target_domain:
        return ""

    found = EMAIL_RE.findall(text)
    out = []
    for e in found:
        local, _, _domain = e.rpartition('@')
        out.append(f"{local}@{target_domain}")
    return "\n".join(out)

def run_cli(target_domain: str):
    """Hỗ trợ chạy qua pipe/CLI: đọc stdin, in kết quả ra stdout."""
    if sys.stdin.isatty():
        return False  # không có dữ liệu từ stdin
    raw = sys.stdin.read()
    print(convert_block(raw, target_domain))
    return True

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Mail -> Custom Domain (đổi mọi domain)")
        self.geometry("900x620")
        self.minsize(720, 480)

        # ===== ROW 0: Domain đích =====
        domain_frame = ttk.Frame(self)
        domain_frame.grid(row=0, column=0, sticky="ew", padx=10, pady=(10, 6))
        domain_frame.columnconfigure(1, weight=1)
        ttk.Label(domain_frame, text="Đuôi mới (domain, không cần @):").grid(row=0, column=0, sticky="w")
        self.domain_var = tk.StringVar(value="lolenzo.com")
        self.domain_entry = ttk.Entry(domain_frame, textvariable=self.domain_var)
        self.domain_entry.grid(row=0, column=1, sticky="ew", padx=(8, 0))

        # ===== ROW 1: Hướng dẫn =====
        ttk.Label(self, text="Dán khối email (cách nhau bởi khoảng trắng, dấu phẩy, xuống dòng...):").grid(
            row=1, column=0, sticky="w", padx=10, pady=(4, 4)
        )

        # ===== ROW 2: Ô Input =====
        self.input_txt = tk.Text(self, wrap="word")
        self.input_txt.grid(row=2, column=0, sticky="nsew", padx=10, pady=(0, 10))
        self.rowconfigure(2, weight=1)
        self.columnconfigure(0, weight=1)

        # ===== ROW 3: Nút bấm =====
        btn_frame = ttk.Frame(self)
        btn_frame.grid(row=3, column=0, sticky="ew", padx=10, pady=4)
        for c in range(4):
            btn_frame.columnconfigure(c, weight=1)

        ttk.Button(btn_frame, text="Paste", command=self.paste_clip).grid(row=0, column=0, padx=4)
        ttk.Button(btn_frame, text="Convert", command=self.do_convert).grid(row=0, column=1, padx=4)
        ttk.Button(btn_frame, text="Copy Output", command=self.copy_output).grid(row=0, column=2, padx=4)
        ttk.Button(btn_frame, text="Clear", command=self.clear_all).grid(row=0, column=3, padx=4)

        # ===== ROW 4: Nhãn Output =====
        ttk.Label(self, text="Kết quả (mỗi email một dòng – copy cả khối):").grid(
            row=4, column=0, sticky="w", padx=10, pady=(10, 4)
        )

        # ===== ROW 5: Ô Output =====
        self.output_txt = tk.Text(self, wrap="none")
        self.output_txt.grid(row=5, column=0, sticky="nsew", padx=10, pady=(0, 10))
        self.rowconfigure(5, weight=1)

    def paste_clip(self):
        try:
            self.input_txt.delete("1.0", "end")
            self.input_txt.insert("1.0", self.clipboard_get())
        except tk.TclError:
            messagebox.showwarning("Paste", "Clipboard rỗng hoặc không chứa văn bản.")

    def do_convert(self):
        domain = self.domain_var.get().strip().lstrip('@')
        if not domain:
            messagebox.showwarning("Domain", "Hãy nhập domain đích (vd: lolenzo.com, tmilee.top).")
            self.domain_entry.focus_set()
            return
        raw = self.input_txt.get("1.0", "end")
        result = convert_block(raw, domain)
        self.output_txt.delete("1.0", "end")
        self.output_txt.insert("1.0", result)
        # Auto-copy cho tiện
        if result.strip():
            self.clipboard_clear()
            self.clipboard_append(result)
            try:
                self.update()
            except tk.TclError:
                pass

    def copy_output(self):
        result = self.output_txt.get("1.0", "end").strip()
        if not result:
            messagebox.showinfo("Copy", "Không có nội dung để copy.")
            return
        self.clipboard_clear()
        self.clipboard_append(result)
        try:
            self.update()
        except tk.TclError:
            pass
        messagebox.showinfo("Copy", "Đã copy khối kết quả vào clipboard.")

    def clear_all(self):
        self.input_txt.delete("1.0", "end")
        self.output_txt.delete("1.0", "end")

def main():
    parser = argparse.ArgumentParser(description="Đổi MỌI email sang domain tùy chọn, mỗi email một dòng.")
    parser.add_argument("--to", "-t", help="Domain đích (vd: lolenzo.com hoặc tmilee.top). Bỏ @.", default="lolenzo.com")
    args, _ = parser.parse_known_args()

    # CLI mode (đọc stdin) nếu có pipe
    if run_cli(args.to):
        return

    # GUI
    App().mainloop()

if __name__ == "__main__":
    main()
