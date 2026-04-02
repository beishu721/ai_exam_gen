import customtkinter as ctk
from gui.tab_knowledge import KnowledgeTab
from gui.tab_generate import GenerateTab
from gui.tab_practice import PracticeTab
from gui.tab_settings import SettingsTab
from database import Database

class MainWindow:
    def __init__(self):
        # 初始化数据库
        self.db = Database()
        
        # 设置主题
        ctk.set_appearance_mode("light")  # "system", "light", "dark"
        ctk.set_default_color_theme("blue")  # "blue", "green", "dark-blue"
        
        # 创建主窗口
        self.root = ctk.CTk()
        self.root.title("AI试题生成机")
        self.root.geometry("1200x800")
        self.root.minsize(1000, 600)
        
        # 创建主框架
        self.create_main_frame()
        
        # 创建左侧导航栏
        self.create_sidebar()
        
        # 创建右侧内容区
        self.create_content_frame()
        
        # 创建各个标签页
        self.create_tabs()
        
        # 默认显示知识库标签页
        self.show_tab("knowledge")
        
    def create_main_frame(self):
        """创建主框架"""
        self.main_frame = ctk.CTkFrame(self.root)
        self.main_frame.pack(fill=ctk.BOTH, expand=True, padx=10, pady=10)
    
    def create_sidebar(self):
        """创建左侧导航栏"""
        self.sidebar = ctk.CTkFrame(self.main_frame, width=200, corner_radius=10)
        self.sidebar.pack(side=ctk.LEFT, fill=ctk.Y, padx=5, pady=5)
        
        # 标题
        self.title_label = ctk.CTkLabel(
            self.sidebar, 
            text="AI试题生成机", 
            font=ctk.CTkFont(size=20, weight="bold")
        )
        self.title_label.pack(pady=20, padx=10)
        
        # 导航按钮
        self.nav_buttons = {}
        
        # 知识库按钮
        self.nav_buttons["knowledge"] = ctk.CTkButton(
            self.sidebar, 
            text="📚 知识库管理", 
            command=lambda: self.show_tab("knowledge"),
            font=ctk.CTkFont(size=14),
            height=50,
            corner_radius=8
        )
        self.nav_buttons["knowledge"].pack(pady=5, padx=10, fill=ctk.X)
        
        # 生成试题按钮
        self.nav_buttons["generate"] = ctk.CTkButton(
            self.sidebar, 
            text="🎯 试题生成", 
            command=lambda: self.show_tab("generate"),
            font=ctk.CTkFont(size=14),
            height=50,
            corner_radius=8
        )
        self.nav_buttons["generate"].pack(pady=5, padx=10, fill=ctk.X)
        
        # 练习/考试模式按钮
        self.nav_buttons["practice"] = ctk.CTkButton(
            self.sidebar, 
            text="📝 练习/考试", 
            command=lambda: self.show_tab("practice"),
            font=ctk.CTkFont(size=14),
            height=50,
            corner_radius=8
        )
        self.nav_buttons["practice"].pack(pady=5, padx=10, fill=ctk.X)
        
        # 设置按钮
        self.nav_buttons["settings"] = ctk.CTkButton(
            self.sidebar, 
            text="⚙️ 设置", 
            command=lambda: self.show_tab("settings"),
            font=ctk.CTkFont(size=14),
            height=50,
            corner_radius=8
        )
        self.nav_buttons["settings"].pack(pady=5, padx=10, fill=ctk.X)
    
    def create_content_frame(self):
        """创建右侧内容区"""
        self.content_frame = ctk.CTkFrame(self.main_frame, corner_radius=10)
        self.content_frame.pack(side=ctk.LEFT, fill=ctk.BOTH, expand=True, padx=5, pady=5)
    
    def create_tabs(self):
        """创建各个标签页"""
        self.tabs = {
            "knowledge": KnowledgeTab(self.content_frame, self.db),
            "generate": GenerateTab(self.content_frame, self.db),
            "practice": PracticeTab(self.content_frame, self.db),
            "settings": SettingsTab(self.content_frame)
        }
    
    def show_tab(self, tab_name):
        """显示指定的标签页"""
        # 隐藏所有标签页
        for tab in self.tabs.values():
            tab.frame.pack_forget()
        
        # 高亮当前导航按钮
        for name, button in self.nav_buttons.items():
            if name == tab_name:
                button.configure(fg_color="#3b8ed0", hover_color="#36719f")
            else:
                button.configure(fg_color="#d9d9d9", hover_color="#c0c0c0")
        
        # 显示选中的标签页
        self.tabs[tab_name].frame.pack(fill=ctk.BOTH, expand=True, padx=10, pady=10)
        
        # 刷新标签页数据
        if tab_name == "generate":
            self.tabs["generate"].load_materials()
        elif tab_name == "practice":
            # 可以添加练习页的刷新逻辑
            pass
    
    def run(self):
        """运行主程序"""
        self.root.mainloop()
    
    def destroy(self):
        """销毁主窗口"""
        self.db.close()
        self.root.destroy()