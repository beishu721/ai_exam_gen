import os
import json
from pypdf import PdfReader
from docx import Document

class FileParser:
    @staticmethod
    def parse_file(file_path):
        """解析不同类型的文件，返回文本内容"""
        file_ext = os.path.splitext(file_path)[1].lower()
        
        if file_ext == '.pdf':
            return FileParser.parse_pdf(file_path)
        elif file_ext == '.docx':
            return FileParser.parse_word(file_path)
        elif file_ext == '.txt':
            return FileParser.parse_txt(file_path)
        else:
            raise ValueError(f"不支持的文件类型: {file_ext}")
    
    @staticmethod
    def parse_pdf(file_path):
        """解析PDF文件"""
        try:
            reader = PdfReader(file_path)
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
            return text
        except Exception as e:
            raise ValueError(f"解析PDF文件错误: {e}")
    
    @staticmethod
    def parse_word(file_path):
        """解析Word文件"""
        try:
            doc = Document(file_path)
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text
        except Exception as e:
            raise ValueError(f"解析Word文件错误: {e}")
    
    @staticmethod
    def parse_txt(file_path):
        """解析TXT文件"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except UnicodeDecodeError:
            # 尝试使用GBK编码
            with open(file_path, 'r', encoding='gbk') as f:
                return f.read()
        except Exception as e:
            raise ValueError(f"解析TXT文件错误: {e}")

class JSONValidator:
    @staticmethod
    def validate_questions_json(json_str):
        """验证AI生成的题目JSON格式是否正确"""
        try:
            questions = json.loads(json_str)
            
            if not isinstance(questions, list):
                raise ValueError("JSON根元素必须是数组")
            
            for i, question in enumerate(questions):
                if not isinstance(question, dict):
                    raise ValueError(f"第{i+1}题必须是对象")
                
                # 验证共同字段
                required_fields = ['type', 'knowledge_tag', 'question', 'answer', 'explanation']
                for field in required_fields:
                    if field not in question:
                        raise ValueError(f"第{i+1}题缺少必填字段: {field}")
                
                # 验证题型
                if question['type'] not in ['single_choice', 'fill_blank']:
                    raise ValueError(f"第{i+1}题题型无效，必须是 single_choice 或 fill_blank")
                
                # 验证单选题特有字段
                if question['type'] == 'single_choice':
                    if 'options' not in question:
                        raise ValueError(f"第{i+1}题（单选题）缺少选项字段")
                    
                    options = question['options']
                    if not isinstance(options, dict):
                        raise ValueError(f"第{i+1}题选项必须是对象")
                    
                    # 验证选项格式
                    required_options = ['A', 'B', 'C', 'D']
                    for option in required_options:
                        if option not in options:
                            raise ValueError(f"第{i+1}题缺少选项: {option}")
                
                # 验证答案格式
                if question['type'] == 'single_choice':
                    if question['answer'] not in ['A', 'B', 'C', 'D']:
                        raise ValueError(f"第{i+1}题答案无效，必须是 A、B、C 或 D")
        
        except json.JSONDecodeError as e:
            raise ValueError(f"JSON格式错误: {e}")
        except Exception as e:
            raise ValueError(f"题目JSON验证失败: {e}")
        
        return questions
    
    @staticmethod
    def validate_json(json_str):
        """通用JSON验证"""
        try:
            return json.loads(json_str)
        except json.JSONDecodeError as e:
            raise ValueError(f"JSON格式错误: {e}")

def format_file_size(size_in_bytes):
    """格式化文件大小"""
    if size_in_bytes < 1024:
        return f"{size_in_bytes} B"
    elif size_in_bytes < 1024 * 1024:
        return f"{size_in_bytes / 1024:.2f} KB"
    elif size_in_bytes < 1024 * 1024 * 1024:
        return f"{size_in_bytes / (1024 * 1024):.2f} MB"
    else:
        return f"{size_in_bytes / (1024 * 1024 * 1024):.2f} GB"

def get_file_info(file_path):
    """获取文件信息"""
    if os.path.exists(file_path):
        file_name = os.path.basename(file_path)
        file_size = os.path.getsize(file_path)
        formatted_size = format_file_size(file_size)
        return {
            'name': file_name,
            'size': formatted_size,
            'full_path': file_path
        }
    else:
        raise ValueError(f"文件不存在: {file_path}")

def clean_text(text):
    """清理文本，去除多余的空白字符"""
    if not text:
        return ""
    
    # 去除每行首尾的空白字符
    lines = [line.strip() for line in text.split('\n')]
    # 去除空行
    lines = [line for line in lines if line]
    # 合并为一个字符串
    return '\n'.join(lines)