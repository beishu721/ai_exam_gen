import customtkinter as ctk
from tkinter import messagebox
import json
from datetime import datetime

class PracticeTab:
    def __init__(self, parent_frame, db):
        self.parent_frame = parent_frame
        self.db = db
        self.frame = ctk.CTkFrame(parent_frame)
        
        # 初始化变量
        self.current_mode = "practice"  # "practice" 或 "exam"
        self.all_questions = []
        self.current_batch = []
        self.mistake_bag = []
        self.fail_counts = {}
        self.weak_points = {}
        self.first_round_total = 0
        self.first_round_correct = 0
        self.is_first_round = True
        self.current_question_index = 0
        self.user_answers = []
        
        # 创建界面元素
        self.create_widgets()
    
    def create_widgets(self):
        """创建界面元素"""
        # 标题
        self.title_label = ctk.CTkLabel(
            self.frame, 
            text="📝 练习/考试模式", 
            font=ctk.CTkFont(size=24, weight="bold")
        )
        self.title_label.pack(pady=20)
        
        # 模式切换框架
        self.mode_frame = ctk.CTkFrame(self.frame)
        self.mode_frame.pack(fill=ctk.X, padx=20, pady=10)
        
        # 练习模式按钮
        self.practice_mode_button = ctk.CTkButton(
            self.mode_frame, 
            text="🎯 练习模式", 
            command=lambda: self.switch_mode("practice"),
            font=ctk.CTkFont(size=14),
            width=120,
            height=40
        )
        self.practice_mode_button.pack(side=ctk.LEFT, padx=5)
        
        # 考试模式按钮
        self.exam_mode_button = ctk.CTkButton(
            self.mode_frame, 
            text="📄 考试模式", 
            command=lambda: self.switch_mode("exam"),
            font=ctk.CTkFont(size=14),
            width=120,
            height=40
        )
        self.exam_mode_button.pack(side=ctk.LEFT, padx=5)
        
        # 开始练习按钮
        self.start_button = ctk.CTkButton(
            self.mode_frame, 
            text="▶️ 开始练习", 
            command=self.start_practice,
            font=ctk.CTkFont(size=14),
            width=120,
            height=40
        )
        self.start_button.pack(side=ctk.LEFT, padx=5)
        
        # 停止练习按钮
        self.stop_button = ctk.CTkButton(
            self.mode_frame, 
            text="⏹️ 停止练习", 
            command=self.stop_practice,
            font=ctk.CTkFont(size=14),
            width=120,
            height=40,
            fg_color="#ff5252",
            hover_color="#d32f2f"
        )
        self.stop_button.pack(side=ctk.LEFT, padx=5)
        
        # 错题袋数量
        self.mistake_bag_label = ctk.CTkLabel(
            self.mode_frame, 
            text="错题袋：0", 
            font=ctk.CTkFont(size=14)
        )
        self.mistake_bag_label.pack(side=ctk.RIGHT, padx=10)
        
        # 题目框架
        self.question_frame = ctk.CTkFrame(self.frame)
        self.question_frame.pack(fill=ctk.BOTH, expand=True, padx=20, pady=10)
        
        # 题目信息标签
        self.question_info_label = ctk.CTkLabel(
            self.question_frame, 
            text="请点击开始练习", 
            font=ctk.CTkFont(size=16, weight="bold")
        )
        self.question_info_label.pack(pady=10)
        
        # 题目文本框
        self.question_textbox = ctk.CTkTextbox(
            self.question_frame,
            font=ctk.CTkFont(size=16),
            wrap=ctk.WORD,
            height=150
        )
        self.question_textbox.pack(fill=ctk.X, padx=10, pady=10)
        self.question_textbox.insert(ctk.END, "请点击开始练习按钮开始答题")
        self.question_textbox.configure(state="disabled")
        
        # 选项框架
        self.options_frame = ctk.CTkFrame(self.question_frame)
        self.options_frame.pack(fill=ctk.X, padx=10, pady=10)
        
        # 选项按钮
        self.option_buttons = {}
        self.selected_option = ctk.StringVar()
        
        for option in ["A", "B", "C", "D"]:
            self.option_buttons[option] = ctk.CTkRadioButton(
                self.options_frame,
                text=f"{option}. 选项",
                variable=self.selected_option,
                value=option,
                font=ctk.CTkFont(size=14),
                command=self.on_option_select
            )
            self.option_buttons[option].pack(fill=ctk.X, pady=5, padx=10)
            self.option_buttons[option].configure(state="disabled")
        
        # 填空题输入框
        self.fill_answer_entry = ctk.CTkEntry(
            self.options_frame,
            font=ctk.CTkFont(size=14),
            placeholder_text="请输入答案..."
        )
        self.fill_answer_entry.pack(fill=ctk.X, pady=10, padx=10)
        self.fill_answer_entry.configure(state="disabled")
        
        # 提交按钮框架
        self.submit_frame = ctk.CTkFrame(self.question_frame)
        self.submit_frame.pack(fill=ctk.X, padx=10, pady=10)
        
        # 提交按钮
        self.submit_button = ctk.CTkButton(
            self.submit_frame, 
            text="✅ 提交答案", 
            command=self.submit_answer,
            font=ctk.CTkFont(size=14),
            width=120,
            height=40
        )
        self.submit_button.pack(pady=10)
        self.submit_button.configure(state="disabled")
        
        # 解析框架
        self.explanation_frame = ctk.CTkFrame(self.question_frame)
        self.explanation_frame.pack(fill=ctk.X, padx=10, pady=10)
        
        # 解析标签
        self.explanation_label = ctk.CTkLabel(
            self.explanation_frame, 
            text="解析：", 
            font=ctk.CTkFont(size=14, weight="bold")
        )
        self.explanation_label.pack(anchor=ctk.W, pady=5)
        
        # 解析文本框
        self.explanation_textbox = ctk.CTkTextbox(
            self.explanation_frame,
            font=ctk.CTkFont(size=12),
            wrap=ctk.WORD,
            height=100
        )
        self.explanation_textbox.pack(fill=ctk.X, padx=5, pady=5)
        self.explanation_textbox.configure(state="disabled")
    
    def switch_mode(self, mode):
        """切换模式"""
        self.current_mode = mode
        
        if mode == "practice":
            self.practice_mode_button.configure(fg_color="#3b8ed0", hover_color="#36719f")
            self.exam_mode_button.configure(fg_color="#d9d9d9", hover_color="#c0c0c0")
        else:
            self.exam_mode_button.configure(fg_color="#3b8ed0", hover_color="#36719f")
            self.practice_mode_button.configure(fg_color="#d9d9d9", hover_color="#c0c0c0")
        
        # 重置练习状态
        self.reset_practice()
    
    def start_practice(self):
        """开始练习"""
        # 获取所有题目
        self.all_questions = self.db.get_all_questions()
        
        if not self.all_questions:
            messagebox.showwarning("提示", "暂无题目，请先生成题目")
            return
        
        # 初始化练习状态
        self.reset_practice()
        self.current_batch = self.all_questions.copy()
        self.first_round_total = len(self.all_questions)
        
        # 更新UI
        self.update_mistake_bag_label()
        self.show_current_question()
    
    def reset_practice(self):
        """重置练习状态"""
        self.current_batch = []
        self.mistake_bag = []
        self.fail_counts = {}
        self.weak_points = {}
        self.first_round_total = 0
        self.first_round_correct = 0
        self.is_first_round = True
        self.current_question_index = 0
        self.user_answers = []
        self.selected_option.set("")
        
        # 更新UI
        self.update_mistake_bag_label()
        self.question_info_label.configure(text="请点击开始练习")
        self.question_textbox.configure(state="normal")
        self.question_textbox.delete(1.0, ctk.END)
        self.question_textbox.insert(ctk.END, "请点击开始练习按钮开始答题")
        self.question_textbox.configure(state="disabled")
        
        for btn in self.option_buttons.values():
            btn.configure(state="disabled")
            btn.configure(text=f"{btn.cget('value')}. 选项")
        
        self.fill_answer_entry.configure(state="disabled")
        self.fill_answer_entry.delete(0, ctk.END)
        self.submit_button.configure(state="disabled")
        
        self.explanation_textbox.configure(state="normal")
        self.explanation_textbox.delete(1.0, ctk.END)
        self.explanation_textbox.configure(state="disabled")
    
    def stop_practice(self):
        """停止练习"""
        if messagebox.askyesno("确认停止", "确定要停止练习吗？"):
            self.reset_practice()
    
    def show_current_question(self):
        """显示当前题目"""
        if not self.current_batch:
            self.finish_practice()
            return
        
        # 获取当前题目
        current_question = self.current_batch[0]
        
        # 更新题目信息
        self.question_info_label.configure(
            text=f"第 {self.current_question_index + 1} 题 / 共 {len(self.current_batch)} 题"
        )
        
        # 显示题目文本
        self.question_textbox.configure(state="normal")
        self.question_textbox.delete(1.0, ctk.END)
        self.question_textbox.insert(ctk.END, current_question[4])  # question_text
        self.question_textbox.configure(state="disabled")
        
        # 根据题型显示不同的答题界面
        question_type = current_question[2]  # type
        
        if question_type == "single_choice":
            # 显示单选题选项
            self.show_single_choice_options(current_question)
        else:
            # 显示填空题输入框
            self.show_fill_blank_input()
        
        # 启用提交按钮
        self.submit_button.configure(state="normal")
    
    def show_single_choice_options(self, question):
        """显示单选题选项"""
        # 获取选项
        options_json = question[5]  # options_json
        options = json.loads(options_json)
        
        # 显示选项
        for option, text in options.items():
            self.option_buttons[option].configure(
                text=f"{option}. {text}",
                state="normal"
            )
        
        # 隐藏填空题输入框
        self.fill_answer_entry.configure(state="disabled")
        self.fill_answer_entry.pack_forget()
        
        # 显示选项按钮
        for btn in self.option_buttons.values():
            btn.pack(fill=ctk.X, pady=5, padx=10)
    
    def show_fill_blank_input(self):
        """显示填空题输入框"""
        # 隐藏选项按钮
        for btn in self.option_buttons.values():
            btn.pack_forget()
        
        # 显示填空题输入框
        self.fill_answer_entry.configure(state="normal")
        self.fill_answer_entry.pack(fill=ctk.X, pady=10, padx=10)
    
    def on_option_select(self):
        """选项选择事件"""
        pass
    
    def submit_answer(self):
        """提交答案"""
        if not self.current_batch:
            return
        
        current_question = self.current_batch[0]
        question_type = current_question[2]  # type
        correct_answer = current_question[6]  # answer
        
        # 获取用户答案
        if question_type == "single_choice":
            user_answer = self.selected_option.get()
        else:
            user_answer = self.fill_answer_entry.get().strip()
        
        if not user_answer:
            messagebox.showwarning("提示", "请先选择或输入答案")
            return
        
        # 检查答案
        is_correct = self.check_answer(user_answer, correct_answer)
        
        # 显示解析
        self.show_explanation(current_question, is_correct, user_answer, correct_answer)
        
        # 处理答题结果
        if is_correct:
            self.handle_correct_answer(current_question)
        else:
            self.handle_incorrect_answer(current_question)
        
        # 禁用提交按钮
        self.submit_button.configure(state="disabled")
    
    def check_answer(self, user_answer, correct_answer):
        """检查答案是否正确"""
        return user_answer.strip().lower() == correct_answer.strip().lower()
    
    def show_explanation(self, question, is_correct, user_answer, correct_answer):
        """显示解析"""
        explanation = question[7]  # explanation
        
        self.explanation_textbox.configure(state="normal")
        self.explanation_textbox.delete(1.0, ctk.END)
        
        if is_correct:
            self.explanation_textbox.insert(ctk.END, "✅ 回答正确！\n\n")
        else:
            self.explanation_textbox.insert(ctk.END, f"❌ 回答错误！\n")
            self.explanation_textbox.insert(ctk.END, f"你的答案：{user_answer}\n")
            self.explanation_textbox.insert(ctk.END, f"正确答案：{correct_answer}\n\n")
        
        self.explanation_textbox.insert(ctk.END, f"解析：{explanation}")
        self.explanation_textbox.configure(state="disabled")
    
    def handle_correct_answer(self, question):
        """处理正确答案"""
        # 更新首轮正确率
        if self.is_first_round:
            self.first_round_correct += 1
        
        # 重置错误计数
        self.fail_counts[question[0]] = 0
        
        # 从当前批次移除
        self.current_batch.remove(question)
        
        # 继续下一题
        self.current_question_index += 1
        self.selected_option.set("")
        self.fill_answer_entry.delete(0, ctk.END)
        
        # 延迟显示下一题
        self.frame.after(2000, self.show_current_question)
    
    def handle_incorrect_answer(self, question):
        """处理错误答案"""
        question_id = question[0]
        
        # 更新错误计数
        self.fail_counts[question_id] = self.fail_counts.get(question_id, 0) + 1
        
        # 记录薄弱知识点
        knowledge_tag = question[3]  # knowledge_tag
        self.weak_points[knowledge_tag] = self.weak_points.get(knowledge_tag, 0) + 1
        
        # 检查3次错误熔断机制
        if self.fail_counts[question_id] >= 3:
            messagebox.showinfo(
                "提示", 
                f"⚠️ 该题连续错误3次！已移入【需复习知识点：{knowledge_tag}】"
            )
            
            # 移出循环，不再死磕
            self.current_batch.remove(question)
            
            # 确保不在错题袋
            if question in self.mistake_bag:
                self.mistake_bag.remove(question)
        else:
            # 加入错题袋
            if question not in self.mistake_bag:
                self.mistake_bag.append(question)
        
        # 继续下一题
        self.current_question_index += 1
        self.selected_option.set("")
        self.fill_answer_entry.delete(0, ctk.END)
        
        # 延迟显示下一题
        self.frame.after(2000, self.show_current_question)
    
    def finish_practice(self):
        """完成练习"""
        if self.mistake_bag:
            # 还有错题，询问是否开始错题重练
            confirm_restart = messagebox.askyesno(
                "本轮结束", 
                f"本轮完成。错题共 {len(self.mistake_bag)} 道，是否开始错题重练？"
            )
            
            if confirm_restart:
                # 开始错题重练
                self.current_batch = self.mistake_bag.copy()
                self.mistake_bag.clear()
                self.is_first_round = False
                self.current_question_index = 0
                self.show_current_question()
                return
        
        # 生成报告
        self.generate_report()
        
        # 重置练习
        self.reset_practice()
    
    def generate_report(self):
        """生成练习报告"""
        if self.first_round_total == 0:
            return
        
        # 计算首轮正确率
        first_round_correct_rate = self.first_round_correct / self.first_round_total if self.first_round_total > 0 else 0
        
        # 保存练习记录
        start_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # 转换薄弱知识点为列表格式
        weak_points_list = [
            {"tag": tag, "count": count} 
            for tag, count in sorted(self.weak_points.items(), key=lambda x: x[1], reverse=True)
        ]
        
        # 保存到数据库
        self.db.add_practice_log(
            start_time,
            self.first_round_total,
            first_round_correct_rate,
            weak_points_list
        )
        
        # 显示报告
        self.show_report(first_round_correct_rate, weak_points_list)
    
    def show_report(self, correct_rate, weak_points):
        """显示练习报告"""
        report = f"""
🎉 练习完成！

📊 练习报告：
- 总题数：{self.first_round_total} 道
- 首轮正确率：{correct_rate:.2%}

📌 薄弱知识点：
"""
        
        if weak_points:
            for point in weak_points[:5]:  # 显示前5个薄弱知识点
                report += f"- {point['tag']}：错误 {point['count']} 次\n"
        else:
            report += "- 暂无薄弱知识点\n"
        
        report += "\n💪 继续加油！"
        
        messagebox.showinfo("练习报告", report)
    
    def update_mistake_bag_label(self):
        """更新错题袋数量标签"""
        self.mistake_bag_label.configure(text=f"错题袋：{len(self.mistake_bag)}")
