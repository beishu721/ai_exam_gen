import customtkinter as ctk
from tkinter import messagebox
from config import Config

class SettingsTab:
    def __init__(self, parent_frame):
        self.parent_frame = parent_frame
        self.frame = ctk.CTkFrame(parent_frame)
        self.config = Config()
        
        # 创建界面元素
        self.create_widgets()
        
        # 加载当前配置
        self.load_config()
    
    def create_widgets(self):
        """创建界面元素"""
        # 标题
        self.title_label = ctk.CTkLabel(
            self.frame, 
            text="⚙️ 设置", 
            font=ctk.CTkFont(size=24, weight="bold")
        )
        self.title_label.pack(pady=20)
        
        # 配置框架
        self.config_frame = ctk.CTkFrame(self.frame)
        self.config_frame.pack(fill=ctk.X, padx=20, pady=10)
        
        # API Key标签
        self.api_key_label = ctk.CTkLabel(
            self.config_frame, 
            text="API Key：", 
            font=ctk.CTkFont(size=14)
        )
        self.api_key_label.grid(row=0, column=0, padx=10, pady=10, sticky=ctk.W)
        
        # API Key输入框
        self.api_key_entry = ctk.CTkEntry(
            self.config_frame, 
            font=ctk.CTkFont(size=14),
            width=300,
            show="*"
        )
        self.api_key_entry.grid(row=0, column=1, padx=10, pady=10, sticky=ctk.W)
        
        # 显示/隐藏API Key按钮
        self.toggle_api_key_button = ctk.CTkButton(
            self.config_frame, 
            text="👁️", 
            command=self.toggle_api_key_visibility,
            font=ctk.CTkFont(size=10),
            width=30,
            height=25
        )
        self.toggle_api_key_button.grid(row=0, column=2, padx=5, pady=10, sticky=ctk.W)
        
        # Base URL标签
        self.base_url_label = ctk.CTkLabel(
            self.config_frame, 
            text="Base URL：", 
            font=ctk.CTkFont(size=14)
        )
        self.base_url_label.grid(row=1, column=0, padx=10, pady=10, sticky=ctk.W)
        
        # Base URL输入框
        self.base_url_entry = ctk.CTkEntry(
            self.config_frame, 
            font=ctk.CTkFont(size=14),
            width=300
        )
        self.base_url_entry.grid(row=1, column=1, padx=10, pady=10, sticky=ctk.W)
        
        # 模型名标签
        self.model_label = ctk.CTkLabel(
            self.config_frame, 
            text="模型名：", 
            font=ctk.CTkFont(size=14)
        )
        self.model_label.grid(row=2, column=0, padx=10, pady=10, sticky=ctk.W)
        
        # 模型名输入框
        self.model_entry = ctk.CTkEntry(
            self.config_frame, 
            font=ctk.CTkFont(size=14),
            width=300
        )
        self.model_entry.grid(row=2, column=1, padx=10, pady=10, sticky=ctk.W)
        
        # 最大Token数标签
        self.max_tokens_label = ctk.CTkLabel(
            self.config_frame, 
            text="最大Token数：", 
            font=ctk.CTkFont(size=14)
        )
        self.max_tokens_label.grid(row=3, column=0, padx=10, pady=10, sticky=ctk.W)
        
        # 最大Token数输入框
        self.max_tokens_entry = ctk.CTkEntry(
            self.config_frame, 
            font=ctk.CTkFont(size=14),
            width=300
        )
        self.max_tokens_entry.grid(row=3, column=1, padx=10, pady=10, sticky=ctk.W)
        
        # 保存按钮
        self.save_button = ctk.CTkButton(
            self.config_frame, 
            text="💾 保存配置", 
            command=self.save_config,
            font=ctk.CTkFont(size=14),
            width=150,
            height=40
        )
        self.save_button.grid(row=4, column=0, columnspan=3, pady=20, padx=10)
        
        # 说明框架
        self.info_frame = ctk.CTkFrame(self.frame)
        self.info_frame.pack(fill=ctk.BOTH, expand=True, padx=20, pady=10)
        
        # 说明文本
        self.info_text = ctk.CTkTextbox(
            self.info_frame,
            font=ctk.CTkFont(size=12),
            wrap=ctk.WORD
        )
        self.info_text.pack(fill=ctk.BOTH, expand=True, padx=5, pady=5)
        
        info_content = """
📖 设置说明：

1. API Key：
   - 请输入您的OpenAI API Key或兼容API的Key
   - 格式示例：sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

2. Base URL：
   - 默认为OpenAI官方API地址：https://api.openai.com/v1
   - 如使用其他兼容API服务，请修改为对应地址

3. 模型名：
   - 默认为gpt-3.5-turbo
   - 可根据需要修改为其他可用模型，如gpt-4等

4. 最大Token数：
   - 控制AI生成内容的最大长度
   - 默认为2000，可根据需要调整

💡 提示：
- 配置保存后立即生效
- 请确保API Key和Base URL的正确性
- 如使用本地大模型，请确保Base URL指向正确的本地服务地址
        """
        
        self.info_text.insert(ctk.END, info_content)
        self.info_text.configure(state="disabled")
    
    def load_config(self):
        """加载当前配置"""
        self.api_key_entry.delete(0, ctk.END)
        self.api_key_entry.insert(0, self.config.get_api_key())
        
        self.base_url_entry.delete(0, ctk.END)
        self.base_url_entry.insert(0, self.config.get_base_url())
        
        self.model_entry.delete(0, ctk.END)
        self.model_entry.insert(0, self.config.get_model())
        
        self.max_tokens_entry.delete(0, ctk.END)
        self.max_tokens_entry.insert(0, str(self.config.get_max_tokens()))
    
    def save_config(self):
        """保存配置"""
        try:
            # 获取输入的值
            api_key = self.api_key_entry.get().strip()
            base_url = self.base_url_entry.get().strip()
            model = self.model_entry.get().strip()
            max_tokens = int(self.max_tokens_entry.get().strip())
            
            # 保存配置
            self.config.set_api_key(api_key)
            self.config.set_base_url(base_url)
            self.config.set_model(model)
            self.config.set_max_tokens(max_tokens)
            
            # 显示成功信息
            messagebox.showinfo("成功", "配置保存成功！")
            
        except ValueError as e:
            messagebox.showerror("错误", f"配置保存失败：{e}")
        except Exception as e:
            messagebox.showerror("错误", f"配置保存失败：{e}")
    
    def toggle_api_key_visibility(self):
        """切换API Key的可见性"""
        current_show = self.api_key_entry.cget("show")
        if current_show == "*":
            self.api_key_entry.configure(show="")
            self.toggle_api_key_button.configure(text="🙈")
        else:
            self.api_key_entry.configure(show="*")
            self.toggle_api_key_button.configure(text="👁️")