"""
CodeAlpha - Artificial Intelligence Internship
TASK 1: Language Translation Tool

A simple desktop GUI application that lets a user type text, choose a
source and target language, and get a translated result instantly.

Uses the `deep-translator` library (wraps Google Translate) so no API
key is required.

Install dependencies:
    pip install deep-translator

Run:
    python translation_tool.py
"""

import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator

# A representative set of languages (code: name).
# deep_translator.GoogleTranslator.get_supported_languages() can fetch
# the full list dynamically, but a fixed dict keeps the UI fast & simple.
LANGUAGES = {
    "auto": "Detect Language",
    "en": "English",
    "es": "Spanish",
    "fr": "French",
    "de": "German",
    "hi": "Hindi",
    "it": "Italian",
    "pt": "Portuguese",
    "ru": "Russian",
    "ja": "Japanese",
    "ko": "Korean",
    "zh-CN": "Chinese (Simplified)",
    "ar": "Arabic",
    "bn": "Bengali",
    "ur": "Urdu",
    "tr": "Turkish",
    "nl": "Dutch",
    "ta": "Tamil",
    "te": "Telugu",
    "mr": "Marathi",
    "gu": "Gujarati",
}

NAME_TO_CODE = {v: k for k, v in LANGUAGES.items()}


class TranslationApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("AI Language Translator - CodeAlpha")
        self.geometry("640x520")
        self.configure(bg="#f4f6f8")
        self.resizable(False, False)

        self._build_ui()

    def _build_ui(self):
        title = tk.Label(
            self, text="🌐 Language Translation Tool",
            font=("Segoe UI", 18, "bold"), bg="#f4f6f8", fg="#1a237e"
        )
        title.pack(pady=(20, 10))

        # ---- Language selectors ----
        lang_frame = tk.Frame(self, bg="#f4f6f8")
        lang_frame.pack(pady=5)

        tk.Label(lang_frame, text="From:", bg="#f4f6f8",
                 font=("Segoe UI", 11)).grid(row=0, column=0, padx=5)
        self.source_lang = ttk.Combobox(
            lang_frame, values=list(LANGUAGES.values()),
            state="readonly", width=20
        )
        self.source_lang.set("Detect Language")
        self.source_lang.grid(row=0, column=1, padx=5)

        swap_btn = tk.Button(
            lang_frame, text="⇄", font=("Segoe UI", 12, "bold"),
            command=self._swap_languages, width=3, bg="#e0e0e0"
        )
        swap_btn.grid(row=0, column=2, padx=10)

        tk.Label(lang_frame, text="To:", bg="#f4f6f8",
                 font=("Segoe UI", 11)).grid(row=0, column=3, padx=5)
        self.target_lang = ttk.Combobox(
            lang_frame, values=[v for k, v in LANGUAGES.items() if k != "auto"],
            state="readonly", width=20
        )
        self.target_lang.set("Spanish")
        self.target_lang.grid(row=0, column=4, padx=5)

        # ---- Input box ----
        tk.Label(self, text="Enter text:", bg="#f4f6f8",
                 font=("Segoe UI", 11)).pack(anchor="w", padx=30, pady=(20, 0))
        self.input_text = tk.Text(self, height=8, width=70, font=("Segoe UI", 11),
                                   wrap="word", relief="solid", borderwidth=1)
        self.input_text.pack(padx=30, pady=5)

        # ---- Buttons ----
        btn_frame = tk.Frame(self, bg="#f4f6f8")
        btn_frame.pack(pady=10)

        translate_btn = tk.Button(
            btn_frame, text="Translate", font=("Segoe UI", 11, "bold"),
            bg="#1a237e", fg="white", padx=20, pady=6,
            command=self._translate
        )
        translate_btn.grid(row=0, column=0, padx=10)

        clear_btn = tk.Button(
            btn_frame, text="Clear", font=("Segoe UI", 11),
            padx=20, pady=6, command=self._clear
        )
        clear_btn.grid(row=0, column=1, padx=10)

        copy_btn = tk.Button(
            btn_frame, text="Copy Result", font=("Segoe UI", 11),
            padx=20, pady=6, command=self._copy_result
        )
        copy_btn.grid(row=0, column=2, padx=10)

        # ---- Output box ----
        tk.Label(self, text="Translated text:", bg="#f4f6f8",
                 font=("Segoe UI", 11)).pack(anchor="w", padx=30, pady=(10, 0))
        self.output_text = tk.Text(self, height=8, width=70, font=("Segoe UI", 11),
                                    wrap="word", relief="solid", borderwidth=1,
                                    bg="#eef1f7")
        self.output_text.pack(padx=30, pady=5)

    def _swap_languages(self):
        src, tgt = self.source_lang.get(), self.target_lang.get()
        if src == "Detect Language":
            return  # can't swap when source is auto-detect
        self.source_lang.set(tgt)
        self.target_lang.set(src)

    def _translate(self):
        text = self.input_text.get("1.0", tk.END).strip()
        if not text:
            messagebox.showwarning("Empty Input", "Please enter some text to translate.")
            return

        src_code = NAME_TO_CODE.get(self.source_lang.get(), "auto")
        tgt_code = NAME_TO_CODE.get(self.target_lang.get(), "en")

        try:
            result = GoogleTranslator(source=src_code, target=tgt_code).translate(text)
        except Exception as exc:
            messagebox.showerror("Translation Error", f"Could not translate text:\n{exc}")
            return

        self.output_text.delete("1.0", tk.END)
        self.output_text.insert(tk.END, result)

    def _clear(self):
        self.input_text.delete("1.0", tk.END)
        self.output_text.delete("1.0", tk.END)

    def _copy_result(self):
        result = self.output_text.get("1.0", tk.END).strip()
        if result:
            self.clipboard_clear()
            self.clipboard_append(result)
            messagebox.showinfo("Copied", "Translated text copied to clipboard!")


if __name__ == "__main__":
    app = TranslationApp()
    app.mainloop()
