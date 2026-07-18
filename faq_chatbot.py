"""
CodeAlpha - Artificial Intelligence Internship
TASK 2: Chatbot for FAQs

A simple FAQ chatbot that:
  1. Stores a collection of Frequently Asked Questions and answers.
  2. Preprocesses text (lowercasing, punctuation removal, stopword-lite cleanup).
  3. Uses TF-IDF + cosine similarity to find the closest matching FAQ
     to the user's question.
  4. Displays the best matching answer in a simple chat-style UI.

Install dependencies:
    pip install scikit-learn

Run:
    python faq_chatbot.py
"""

import re
import tkinter as tk
from tkinter import font as tkfont

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ---------------------------------------------------------------------
# 1. FAQ Knowledge base — edit/extend this with your own product's FAQs
# ---------------------------------------------------------------------
FAQS = [
    {
        "question": "What is CodeAlpha?",
        "answer": "CodeAlpha is a tech development company offering internship "
                  "programs in domains like AI, Web Development, and Android Development."
    },
    {
        "question": "How long is the internship?",
        "answer": "Internship duration varies by program, typically 1 to 3 months, "
                  "as mentioned in your offer letter."
    },
    {
        "question": "Is the internship paid?",
        "answer": "Most CodeAlpha internships are unpaid but provide certificates, "
                  "experience, and placement support."
    },
    {
        "question": "How do I get my completion certificate?",
        "answer": "You will receive a QR-verified completion certificate after "
                  "successfully submitting all required tasks."
    },
    {
        "question": "How many tasks do I need to complete?",
        "answer": "You need to complete any 2 or 3 out of the 4 tasks listed for your domain."
    },
    {
        "question": "Where do I submit my project?",
        "answer": "Upload your source code to a GitHub repository named "
                  "'CodeAlpha_ProjectName' and submit the link using the Submission Form."
    },
    {
        "question": "Do I need to post on LinkedIn?",
        "answer": "Yes, you should share your internship status and a video explanation "
                  "of your project on LinkedIn, tagging @CodeAlpha."
    },
    {
        "question": "What if I miss the deadline?",
        "answer": "Please reach out to the CodeAlpha support team as soon as possible "
                  "to discuss an extension or alternative arrangement."
    },
    {
        "question": "Will I get a letter of recommendation?",
        "answer": "A Letter of Recommendation is provided based on your performance "
                  "during the internship."
    },
    {
        "question": "How can I contact support?",
        "answer": "You can reach CodeAlpha support through the official email or "
                  "LinkedIn page listed in your onboarding email."
    },
]


def preprocess(text: str) -> str:
    """Lowercase, strip punctuation/extra whitespace for better matching."""
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


class FAQChatbot:
    """Wraps the TF-IDF vectorizer and matches user queries to FAQs."""

    def __init__(self, faqs):
        self.faqs = faqs
        self.questions_clean = [preprocess(f["question"]) for f in faqs]
        self.vectorizer = TfidfVectorizer()
        self.faq_matrix = self.vectorizer.fit_transform(self.questions_clean)

    def get_response(self, user_query: str, threshold: float = 0.25):
        clean_query = preprocess(user_query)
        if not clean_query:
            return "Could you please type an actual question?"

        query_vec = self.vectorizer.transform([clean_query])
        similarities = cosine_similarity(query_vec, self.faq_matrix)[0]

        best_idx = similarities.argmax()
        best_score = similarities[best_idx]

        if best_score < threshold:
            return ("I'm not sure I understand. Could you rephrase your question? "
                    "You can ask me about the internship, tasks, certificates, or deadlines.")

        return self.faqs[best_idx]["answer"]


# ---------------------------------------------------------------------
# 2. Simple Tkinter chat UI
# ---------------------------------------------------------------------
class ChatUI(tk.Tk):
    def __init__(self, chatbot: FAQChatbot):
        super().__init__()
        self.chatbot = chatbot
        self.title("CodeAlpha FAQ Chatbot")
        self.geometry("480x620")
        self.configure(bg="#eef1f7")
        self.resizable(False, False)

        self._build_ui()
        self._add_bubble("Hi! I'm the CodeAlpha FAQ bot 🤖\nAsk me anything about the internship.",
                          sender="bot")

    def _build_ui(self):
        header = tk.Label(
            self, text="💬 CodeAlpha FAQ Chatbot",
            font=("Segoe UI", 16, "bold"), bg="#1a237e", fg="white", pady=14
        )
        header.pack(fill="x")

        # Scrollable chat area
        container = tk.Frame(self, bg="#eef1f7")
        container.pack(fill="both", expand=True, padx=8, pady=8)

        self.canvas = tk.Canvas(container, bg="#eef1f7", highlightthickness=0)
        scrollbar = tk.Scrollbar(container, orient="vertical", command=self.canvas.yview)
        self.chat_frame = tk.Frame(self.canvas, bg="#eef1f7")

        self.chat_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        self.canvas.create_window((0, 0), window=self.chat_frame, anchor="nw", width=456)
        self.canvas.configure(yscrollcommand=scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Input row
        input_row = tk.Frame(self, bg="#eef1f7")
        input_row.pack(fill="x", padx=8, pady=8)

        self.entry = tk.Entry(input_row, font=("Segoe UI", 12), relief="solid", borderwidth=1)
        self.entry.pack(side="left", fill="x", expand=True, ipady=8, padx=(0, 8))
        self.entry.bind("<Return>", lambda e: self._send_message())
        self.entry.focus()

        send_btn = tk.Button(
            input_row, text="Send", font=("Segoe UI", 11, "bold"),
            bg="#1a237e", fg="white", padx=16, command=self._send_message
        )
        send_btn.pack(side="right")

    def _add_bubble(self, text: str, sender: str):
        is_user = sender == "user"
        bubble_bg = "#1a237e" if is_user else "#ffffff"
        text_fg = "white" if is_user else "black"
        anchor = "e" if is_user else "w"
        justify = "right" if is_user else "left"

        row = tk.Frame(self.chat_frame, bg="#eef1f7")
        row.pack(fill="x", pady=4, anchor=anchor)

        bubble = tk.Label(
            row, text=text, bg=bubble_bg, fg=text_fg,
            font=("Segoe UI", 11), wraplength=320, justify=justify,
            padx=12, pady=8
        )
        bubble.pack(side="right" if is_user else "left",
                     padx=10)

        # auto-scroll to bottom
        self.update_idletasks()
        self.canvas.yview_moveto(1.0)

    def _send_message(self):
        user_msg = self.entry.get().strip()
        if not user_msg:
            return
        self.entry.delete(0, tk.END)
        self._add_bubble(user_msg, sender="user")

        response = self.chatbot.get_response(user_msg)
        self._add_bubble(response, sender="bot")


if __name__ == "__main__":
    bot = FAQChatbot(FAQS)
    ui = ChatUI(bot)
    ui.mainloop()
