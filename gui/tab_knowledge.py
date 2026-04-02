import customtkinter as ctk
from tkinter import filedialog, messagebox
from utils import FileParser

class KnowledgeTab:
    def __init__(self, parent_frame, db):
        self.parent_frame = parent_frame
        self.db = db
        self.frame = ctk.CTkFrame(parent_frame)
        
        # 创建界面元素
        self.create_widgets()
        
        # 加载文件列表
        self.load_file_list()
    
    def create_widgets(self):
        """创建界面元素"""
        # 标题
        self.title_label = ctk.CTkLabel(
            self.frame, 
            text="📚 知识库管理", 
            font=ctk.CTkFont(size=24, weight="bold")
        )
        self.title_label.pack(pady=20)
        
        # 按钮框架
        self.button_frame = ctk.CTkFrame(self.frame)
        self.button_frame.pack(fill=ctk.X, padx=20, pady=10)
        
        # 上传按钮
        self.upload_button = ctk.CTkButton(
            self.button_frame, 
            text="📁 上传文件", 
            command=self.upload_file,
            font=ctk.CTkFont(size=14),
            width=120,
            height=40
        )
        self.upload_button.pack(side=ctk.LEFT, padx=5)
        
        # 删除按钮
        self.delete_button = ctk.CTkButton(
            self.button_frame, 
            text="🗑️ 删除选中", 
            command=self.delete_selected,
            font=ctk.CTkFont(size=14),
            width=120,
            height=40,
            fg_color="#ff5252",
            hover_color="#d32f2f"
        )
        self.delete_button.pack(side=ctk.LEFT, padx=5)
        
        # 刷新按钮
        self.refresh_button = ctk.CTkButton(
            self.button_frame, 
            text="🔄 刷新列表", 
            command=self.load_file_list,
            font=ctk.CTkFont(size=14),
            width=120,
            height=40
        )
        self.refresh_button.pack(side=ctk.LEFT, padx=5)
        
        # 文件列表框架
        self.list_frame = ctk.CTkFrame(self.frame)
        self.list_frame.pack(fill=ctk.BOTH, expand=True, padx=20, pady=10)
        
        # 滚动条
        self.scrollbar = ctk.CTkScrollbar(self.list_frame)
        self.scrollbar.pack(side=ctk.RIGHT, fill=ctk.Y)
        
        # 文件列表
        self.file_listbox = ctk.CTkTextbox(
            self.list_frame,
            yscrollcommand=self.scrollbar.set,
            font=ctk.CTkFont(size=14),
            wrap=ctk.WORD
        )
        self.file_listbox.pack(fill=ctk.BOTH, expand=True, padx=5, pady=5)
        self.scrollbar.configure(command=self.file_listbox.yview)
        
        # 说明标签
        self.info_label = ctk.CTkLabel(
            self.frame, 
            text="支持上传PDF、Word、TXT文件，文件内容将用于生成试题",
            font=ctk.CTkFont(size=12)
        )
        self.info_label.pack(pady=10)
    
    def upload_file(self):
        """上传文件"""
        file_path = filedialog.askopenfilename(
            title="选择文件",
            filetypes=[
                ("所有支持的文件", "*.pdf *.docx *.txt"),
                ("PDF文件", "*.pdf"),
                ("Word文件", "*.docx"),
                ("文本文件", "*.txt")
            ]
        )
        
        if file_path:
            try:
                # 解析文件
                parser = FileParser()
                content = parser.parse_file(file_path)
                
                # 获取文件名
                import os
                file_name = os.path.basename(file_path)
                
                # 保存到数据库
                material_id = self.db.add_material(file_name, content)
                
                # 显示成功信息
                messagebox.showinfo("成功", f"文件 '{file_name}' 上传成功！")
                
                # 刷新文件列表
                self.load_file_list()
                
            except Exception as e:
                messagebox.showerror("错误", f"上传失败: {e}")
    
    def load_file_list(self):
        """加载文件列表"""
        # 清空列表
        self.file_listbox.delete(1.0, ctk.END)
        
        # 从数据库获取所有资料
        materials = self.db.get_all_materials()
        
        if not materials:
            self.file_listbox.insert(ctk.END, "暂无文件，请先上传文件")
            return
        
        # 显示文件列表
        for material in materials:
            material_id, file_name, _, upload_time = material
            self.file_listbox.insert(ctk.END, f"📄 {file_name} (ID: {material_id}) - 上传时间: {upload_time}\n\n")
    
    def delete_selected(self):
        """删除选中的文件"""
        # 获取当前选中的内容
        selected_text = self.file_listbox.get(ctk.SEL_FIRST, ctk.SEL_LAST)
        
        if not selected_text:
            messagebox.showwarning("提示", "请先选中要删除的文件")
            return
        
        # 提取material_id
        import re
        match = re.search(r"ID: (\d+)", selected_text)
        if not match:
            messagebox.showwarning("提示", "请确保选中了完整的文件信息")
            return
        
        material_id = int(match.group(1))
        
        # 确认删除
        if messagebox.askyesno("确认删除", "确定要删除选中的文件吗？"):
            try:
                # 删除资料
                self.db.delete_material(material_id)
                
                # 显示成功信息
                messagebox.showinfo("成功", "文件删除成功！")
                
                # 刷新文件列表
                self.load_file_list()
                
            except Exception as e:
                messagebox.showerror("错误", f"删除失败: {e}")