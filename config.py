import json
import os

class Config:
    def __init__(self, config_file="config.json"):
        self.config_file = config_file
        self.config = self.load_config()
    
    def load_config(self):
        """加载配置文件"""
        default_config = {
            "api_key": "",
            "base_url": "https://api.openai.com/v1",
            "model": "gpt-3.5-turbo",
            "max_tokens": 2000
        }
        
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, "r", encoding="utf-8") as f:
                    loaded_config = json.load(f)
                    # 合并默认配置和加载的配置，确保所有必要的配置项都存在
                    default_config.update(loaded_config)
            except (json.JSONDecodeError, IOError) as e:
                print(f"加载配置文件错误: {e}")
        
        return default_config
    
    def save_config(self):
        """保存配置到文件"""
        try:
            with open(self.config_file, "w", encoding="utf-8") as f:
                json.dump(self.config, f, ensure_ascii=False, indent=2)
            return True
        except IOError as e:
            print(f"保存配置文件错误: {e}")
            return False
    
    def get(self, key, default=None):
        """获取配置项"""
        return self.config.get(key, default)
    
    def set(self, key, value):
        """设置配置项"""
        self.config[key] = value
        self.save_config()
    
    def get_api_key(self):
        """获取API Key"""
        return self.get("api_key", "")
    
    def set_api_key(self, api_key):
        """设置API Key"""
        self.set("api_key", api_key)
    
    def get_base_url(self):
        """获取Base URL"""
        return self.get("base_url", "https://api.openai.com/v1")
    
    def set_base_url(self, base_url):
        """设置Base URL"""
        self.set("base_url", base_url)
    
    def get_model(self):
        """获取模型名"""
        return self.get("model", "gpt-3.5-turbo")
    
    def set_model(self, model):
        """设置模型名"""
        self.set("model", model)
    
    def get_max_tokens(self):
        """获取最大token数"""
        return self.get("max_tokens", 2000)
    
    def set_max_tokens(self, max_tokens):
        """设置最大token数"""
        self.set("max_tokens", max_tokens)