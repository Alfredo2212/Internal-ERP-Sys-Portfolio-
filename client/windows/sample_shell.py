"""Minimal Tkinter shell window for portfolio preview.

Sample only; full UI omitted.
Production menus, forms, grants, and document flows are not included here.
"""

import tkinter as tk
from tkinter import messagebox


class SampleShell(tk.Tk):
    """Tiny desktop shell that shows how the client entrypoint is structured."""

    def __init__(self) -> None:
        super().__init__()
        self.title("Internal ERP — Sample Shell")
        self.geometry("480x220")
        self.resizable(False, False)

        title = tk.Label(
            self,
            text="Internal ERP Sample",
            font=("Segoe UI", 14, "bold"),
        )
        title.pack(pady=(28, 8))

        subtitle = tk.Label(
            self,
            text="Sample only; production modules omitted.",
            font=("Segoe UI", 10),
        )
        subtitle.pack(pady=(0, 16))

        open_btn = tk.Button(
            self,
            text="Buka Info Preview",
            command=self._show_preview_info,
            width=22,
        )
        open_btn.pack()

    def _show_preview_info(self) -> None:
        # UI copy in Indonesian per project convention.
        messagebox.showinfo(
            "Informasi Preview",
            "Ini hanya contoh kerangka klien desktop.\n"
            "Modul produksi, menu lengkap, dan formulir bisnis tidak disertakan.",
        )


def main() -> None:
    app = SampleShell()
    app.mainloop()


if __name__ == "__main__":
    main()
