import customtkinter as ctk
from tkinter import messagebox
from ai_engine import AIEngine
import json

class GenerateTab:
    def __init__(self, parent_frame, db):
        self.parent_frame = parent_frame
        self.db = db
        self.frame = ctk.CTkFrame(parent_frame)
        
        # 创建界面元素
        self.create_widgets()
        
        # 加载资料列表
        self.load_materials()
    
    def create_widgets(self):
        """创建界面元素"""
        # 标题
        self.title_label = ctk.CTkLabel(
            self.frame, 
            text="🎯 试题生成", 
            font=ctk.CTkFont(size=24, weight="bold")
        )
        self.title_label.pack(pady=20)
        
        # 配置框架
        self.config_frame = ctk.CTkFrame(self.frame)
        self.config_frame.pack(fill=ctk.X, padx=20, pady=10)
        
        # 资料选择
        self.material_label = ctk.CTkLabel(
            self.config_frame, 
            text="选择资料：", 
            font=ctk.CTkFont(size=14)
        )
        self.material_label.grid(row=0, column=0, padx=10, pady=10, sticky=ctk.W)
        
        self.material_var = ctk.StringVar()
        self.material_combobox = ctk.CTkComboBox(
            self.config_frame, 
            variable=self.material_var,
            font=ctk.CTkFont(size=14),
            width=300
        )
        self.material_combobox.grid(row=0, column=1, padx=10, pady=10, sticky=ctk.W)
        
        # 单选题数量
        self.choice_label = ctk.CTkLabel(
            self.config_frame, 
            text="单选题数量：", 
            font=ctk.CTkFont(size=14)
        )
        self.choice_label.grid(row=1, column=0, padx=10, pady=10, sticky=ctk.W)
        
        self.choice_var = ctk.StringVar(value="5")
        self.choice_entry = ctk.CTkEntry(
            self.config_frame, 
            textvariable=self.choice_var,
            font=ctk.CTkFont(size=14),
            width=100
        )
        self.choice_entry.grid(row=1, column=1, padx=10, pady=10, sticky=ctk.W)
        
        # 填空题数量
        self.fill_label = ctk.CTkLabel(
            self.config_frame, 
            text="填空题数量：", 
            font=ctk.CTkFont(size=14)
        )
        self.fill_label.grid(row=2, column=0, padx=10, pady=10, sticky=ctk.W)
        
        self.fill_var = ctk.StringVar(value="5")
        self.fill_entry = ctk.CTkEntry(
            self.config_frame, 
            textvariable=self.fill_var,
            font=ctk.CTkFont(size=14),
            width=100
        )
        self.fill_entry.grid(row=2, column=1, padx=10, pady=10, sticky=ctk.W)
        
        # 生成按钮
        self.generate_button = ctk.CTkButton(
            self.config_frame, 
            text="🚀 生成试题", 
            command=self.generate_questions,
            font=ctk.CTkFont(size=14),
            width=150,
            height=50
        )
        self.generate_button.grid(row=3, column=0, columnspan=2, pady=20, padx=10)
        
        # 进度条
        self.progress_bar = ctk.CTkProgressBar(self.frame, width=400)
        self.progress_bar.pack(pady=10)
        self.progress_bar.set(0)
        
        # 状态标签
        self.status_label = ctk.CTkLabel(
            self.frame, 
            text="准备生成试题...", 
            font=ctk.CTkFont(size=12)
        )
        self.status_label.pack(pady=5)
        
        # 结果框架
        self.result_frame = ctk.CTkFrame(self.frame)
        self.result_frame.pack(fill=ctk.BOTH, expand=True, padx=20, pady=10)
        
        # 结果文本框
        self.result_textbox = ctk.CTkTextbox(
            self.result_frame,
            font=ctk.CTkFont(size=12),
            wrap=ctk.WORD
        )
        self.result_textbox.pack(fill=ctk.BOTH, expand=True, padx=5, pady=5)
    
    def load_materials(self):
        """加载资料列表"""
        materials = self.db.get_all_materials()
        
        if not materials:
            self.material_combobox.configure(values=["暂无资料，请先上传文件"])
            self.material_var.set("暂无资料，请先上传文件")
            return
        
        # 构建选项列表
        options = []
        for material in materials:
            material_id, file_name, _, _ = material
            options.append(f"{file_name} (ID: {material_id})")
        
        self.material_combobox.configure(values=options)
        if options:
            self.material_var.set(options[0])
    
    def generate_questions(self):
        """生成试题"""
        # 获取选中的资料
        selected_material = self.material_var.get()
        if "暂无资料" in selected_material:
            messagebox.showwarning("提示", "请先上传文件")
            return
        
        # 提取material_id
        import re
        match = re.search(r"ID: (\d+)", selected_material)
        if not match:
            messagebox.showwarning("提示", "请选择有效的资料")
            return
        
        material_id = int(match.group(1))
        
        # 获取题目数量
        try:
            num_choice = int(self.choice_var.get())
            num_fill = int(self.fill_var.get())
        except ValueError:
            messagebox.showwarning("提示", "题目数量必须是整数")
            return
        
        if num_choice < 1 and num_fill < 1:
            messagebox.showwarning("提示", "至少需要生成1道题目")
            return
        
        # 显示加载状态
        self.status_label.configure(text="正在生成试题，请稍候...")
        self.progress_bar.set(0.3)
        self.frame.update()
        
        try:
            # 获取资料内容
            material = self.db.get_material_by_id(material_id)
            if not material:
                messagebox.showerror("错误", "未找到选中的资料")
                return
            
            file_content = material[2]  # content_text
            
            # 调用AI引擎生成题目
            ai_engine = AIEngine()
            questions = ai_engine.generate_questions(file_content, num_choice, num_fill)
            
            # 显示生成进度
            self.progress_bar.set(0.7)
            self.frame.update()
            
            # 保存题目到数据库
            question_list = []
            for q in questions:
                question_type = q["type"]
                knowledge_tag = q["knowledge_tag"]
                question_text = q["question"]
                
                if question_type == "single_choice":
                    options_json = json.dumps(q["options"], ensure_ascii=False)
                else:
                    options_json = "{}"
                
                answer = q["answer"]
                explanation = q["explanation"]
                
                question_list.append((
                    material_id, 
                    question_type, 
                    knowledge_tag, 
                    question_text, 
                    options_json, 
                    answer, 
                    explanation
                ))
            
            # 批量插入数据库
            self.db.batch_add_questions(question_list)
            
            # 显示完成状态
            self.progress_bar.set(1.0)
            self.status_label.configure(text="试题生成完成！")
            
            # 显示生成结果
            self.show_result(questions)
            
            messagebox.showinfo("成功", f"共生成 {len(questions)} 道题目！")
            
        except Exception as e:
            self.status_label.configure(text="生成失败！")
            self.progress_bar.set(0)
            messagebox.showerror("错误", f"生成试题失败: {e}")
    
    def show_result(self, questions):
        """显示生成结果"""
        # 清空结果文本框
        self.result_textbox.delete(1.0, ctk.END)
        
        # 显示生成的题目
        for i, q in enumerate(questions, 1):
            self.result_textbox.insert(ctk.END, f"\n{'='*50}\n")
            self.result_textbox.insert(ctk.END, f"第 {i} 题\n")
            self.result_textbox.insert(ctk.END, f"题型：{'单选题' if q['type'] == 'single_choice' else '填空题'}\n")
            self.result_textbox.insert(ctk.END, f"知识点：{q['knowledge_tag']}\n")
            self.result_textbox.insert(ctk.END, f"题目：{q['question']}\n")
            
            if q['type'] == 'single_choice':
                self.result_textbox.insert(ctk.END, "选项：\n")
                for option, content in q['options'].items():
                    self.result_textbox.insert(ctk.END, f"  {option}. {content}\n")
            
            self.result_textbox.insert(ctk.END, f"答案：{q['answer']}\n")
            self.result_textbox.insert(ctk.END, f"解析：{q['explanation']}\n")
        
        self.result_textbox.insert(ctk.END, f"\n{'='*50}\n")
        self.result_textbox.insert(ctk.END, f"共生成 {len(questions)} 道题目\n")