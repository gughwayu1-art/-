import tkinter as tk
from tkinter import messagebox, ttk

# 1. 단어 데이터베이스 (원하는 단어를 추가/수정할 수 있습니다)
word_db = {
    "example": {
        "meaning": "예시, 보기",
        "pos": "명사 (Noun)",
        "synonyms": "Instance, Sample, Illustration",
        "antonyms": "Counterexample",
        "example": "This is a great example of how hard work pays off.",
        "example_kr": "이것은 노력이 어떤 결실을 맺는지 보여주는 좋은 예시입니다.",
        "english_def": "A thing characteristic of its kind or illustrating a general rule."
    },
    "resilient": {
        "meaning": "회복력 있는, 탄력 있는",
        "pos": "형용사 (Adjective)",
        "synonyms": "Tough, Flexible, Adaptable",
        "antonyms": "Fragile, Vulnerable",
        "example": "She is a resilient person who never gives up.",
        "example_kr": "그녀는 절대로 포기하지 않는 회복력 있는 사람입니다.",
        "english_def": "Able to withstand or recover quickly from difficult conditions."
    }
}

class VocabApp:
    def __init__(self, root):
        self.root = root
        self.root.title("나만의 영어 단어장")
        self.root.geometry("550x650")
        self.root.configure(bg="#f4f6f9")

        # 메인 타이틀
        title_label = tk.Label(root, text="📘 Personal Vocabulary", font=("Helvetica", 18, "bold"), bg="#f4f6f9", fg="#2c3e50")
        title_label.pack(pady=15)

        # 검색 영역
        search_frame = tk.Frame(root, bg="#f4f6f9")
        search_frame.pack(pady=5)

        tk.Label(search_frame, text="단어 입력:", font=("Helvetica", 11), bg="#f4f6f9").pack(side=tk.LEFT, padx=5)
        self.entry_word = tk.Entry(search_frame, font=("Helvetica", 11), width=20)
        self.entry_word.pack(side=tk.LEFT, padx=5)
        
        btn_search = tk.Button(search_frame, text="검색", command=self.search_word, bg="#3498db", fg="white", font=("Helvetica", 10, "bold"), relief="flat")
        btn_search.pack(side=tk.LEFT, padx=5)

        # 단어 정보 표시 영역 (텍스트 상자)
        self.info_text = tk.Text(root, font=("Helvetica", 10), width=60, height=15, relief="solid", bd=1)
        self.info_text.pack(pady=15, padx=20)

        # 구분선
        ttk.Separator(root, orientation='horizontal').pack(fill='x', padx=20, pady=10)

        # 영영풀이 테스트 영역
        test_frame = tk.LabelFrame(root, text=" 📝 영영풀이 단어 테스트 ", font=("Helvetica", 11, "bold"), bg="#f4f6f9", fg="#8e44ad", padx=10, pady=10)
        test_frame.pack(fill="x", padx=20, pady=5)

        self.lbl_quiz = tk.Label(test_frame, text="[검색 시 영영풀이 퀴즈가 여기에 표시됩니다]", font=("Helvetica", 9, "italic"), bg="#f4f6f9", wraplength=480, justify="left")
        self.lbl_quiz.pack(anchor="w", pady=5)

        answer_frame = tk.Frame(test_frame, bg="#f4f6f9")
        answer_frame.pack(fill="x", pady=5)

        tk.Label(answer_frame, text="정답 제출:", font=("Helvetica", 10), bg="#f4f6f9").pack(side=tk.LEFT, padx=2)
        self.entry_answer = tk.Entry(answer_frame, font=("Helvetica", 10), width=18)
        self.entry_answer.pack(side=tk.LEFT, padx=5)

        btn_check = tk.Button(answer_frame, text="확인", command=self.check_answer, bg="#2ecc71", fg="white", font=("Helvetica", 9, "bold"), relief="flat")
        btn_check.pack(side=tk.LEFT, padx=5)

        self.current_target_word = ""

    def search_word(self):
        word = self.entry_word.get().strip().lower()
        self.info_text.delete("1.0", tk.END)

        if not word:
            messagebox.showwarning("경고", "단어를 입력해주세요!")
            return

        if word in word_db:
            data = word_db[word]
            self.current_target_word = word
            
            # 정보 출력
            result = f"📌 단어: {word.upper()}\n"
            result += f"• 뜻: {data['meaning']}\n"
            result += f"• 품사: {data['pos']}\n"
            result += f"• 유의어: {data['synonyms']}\n"
            result += f"• 반의어: {data['antonyms']}\n\n"
            result += f"📖 예문:\n> {data['example']}\n> ({data['example_kr']})\n"
            
            self.info_text.insert(tk.END, result)

            # 영영풀이 퀴즈 출제
            self.lbl_quiz.config(text=f'Q. "{data["english_def"]}"')
            self.entry_answer.delete(0, tk.END)
        else:
            self.info_text.insert(tk.END, f"'{word}' 단어가 데이터베이스에 없습니다.\n\n`word_db`에 단어를 새로 추가해 보세요!")
            self.lbl_quiz.config(text="[검색 시 영영풀이 퀴즈가 여기에 표시됩니다]")
            self.current_target_word = ""

    def check_answer(self):
        user_ans = self.entry_answer.get().strip().lower()
        
        if not self.current_target_word:
            messagebox.showinfo("안내", "먼저 단어를 검색해 주세요.")
            return

        if user_ans == self.current_target_word:
            messagebox.showinfo("정답!", "🎉 정답입니다! 축하합니다!")
        else:
            messagebox.showerror("오답", f"틀렸습니다. 정답은 [{self.current_target_word}] 입니다.")

# 실행
if __name__ == "__main__":
    root = tk.Tk()
    app = VocabApp(root)
    root.mainloop()
