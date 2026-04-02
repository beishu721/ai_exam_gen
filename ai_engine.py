import json
from openai import OpenAI
from config import Config
from utils import JSONValidator

class AIEngine:
    def __init__(self):
        self.config = Config()
        self.client = self.get_openai_client()
        self.system_prompt = self.get_system_prompt()
    
    def get_openai_client(self):
        """获取OpenAI客户端"""
        api_key = self.config.get_api_key()
        base_url = self.config.get_base_url()
        
        if not api_key:
            raise ValueError("API Key未配置，请先在设置中配置API Key")
        
        return OpenAI(
            api_key=api_key,
            base_url=base_url
        )
    
    def get_system_prompt(self):
        """获取系统提示词"""
        return """
你是一位资深教育命题专家。请根据提供的【知识资料】编写测试题。
规则：
1. 必须输出标准的JSON格式数组，不要包含Markdown标记。
2. 单选题包含A/B/C/D选项，填空题答案需精确。
3. 每道题必须包含"knowledge_tag"(知识点标签，5-10字)。
4. 每道题必须包含详细的"explanation"(解析)。
        """
    
    def get_user_prompt(self, file_content, num_choice, num_fill):
        """获取用户提示词模板"""
        return f"""
请根据【知识资料】生成 {num_choice} 道单项选择题和 {num_fill} 道填空题。
JSON格式要求：
[
  {
    "type": "single_choice",
    "knowledge_tag": "知识点标签",
    "question": "题干",
    "options": {"A": "...", "B": "...", "C": "...", "D": "..."},
    "answer": "A",
    "explanation": "解析"
  },
  {
    "type": "fill_blank",
    "knowledge_tag": "知识点标签",
    "question": "题干(下划线表示空)",
    "answer": "答案",
    "explanation": "解析"
  }
]

【知识资料】：
{file_content}
        """
    
    def generate_questions(self, file_content, num_choice=5, num_fill=5):
        """生成题目"""
        # 确保file_content不为空
        if not file_content.strip():
            raise ValueError("文件内容为空，无法生成题目")
        
        # 限制文件内容长度，避免超过API限制
        max_content_length = 5000
        if len(file_content) > max_content_length:
            file_content = file_content[:max_content_length] + "..."
        
        # 获取用户提示词
        user_prompt = self.get_user_prompt(file_content, num_choice, num_fill)
        
        try:
            # 调用OpenAI API
            response = self.client.chat.completions.create(
                model=self.config.get("model", "gpt-3.5-turbo"),
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                max_tokens=self.config.get("max_tokens", 2000),
                temperature=0.7
            )
            
            # 获取API响应内容
            ai_response = response.choices[0].message.content.strip()
            
            # 验证并解析JSON
            questions = JSONValidator.validate_questions_json(ai_response)
            
            return questions
            
        except Exception as e:
            raise ValueError(f"生成题目失败: {e}")
    
    def regenerate_question(self, file_content, question_type, knowledge_tag=None):
        """重新生成指定类型的题目"""
        if question_type == "single_choice":
            num_choice, num_fill = 1, 0
        else:
            num_choice, num_fill = 0, 1
        
        # 如果指定了知识点标签，在提示词中加入
        if knowledge_tag:
            user_prompt = f"""
请根据【知识资料】生成1道{"单选题" if question_type == "single_choice" else "填空题"}，知识点标签为：{knowledge_tag}。
JSON格式要求与之前相同。

【知识资料】：
{file_content}
            """
        else:
            user_prompt = self.get_user_prompt(file_content, num_choice, num_fill)
        
        try:
            # 调用OpenAI API
            response = self.client.chat.completions.create(
                model=self.config.get("model", "gpt-3.5-turbo"),
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                max_tokens=1000,
                temperature=0.7
            )
            
            # 获取API响应内容
            ai_response = response.choices[0].message.content.strip()
            
            # 验证并解析JSON
            questions = JSONValidator.validate_questions_json(ai_response)
            
            if questions:
                return questions[0]
            else:
                raise ValueError("生成的题目为空")
                
        except Exception as e:
            raise ValueError(f"重新生成题目失败: {e}")