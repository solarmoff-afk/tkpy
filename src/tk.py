import requests
import json
import re

class TK:
    def init(self):
        self.BASE_URL = "https://shaba-games.ru/text_quests/server_v4/"
        self.LIST_URL = f"{self.BASE_URL}getStoriesListByName.php"
        self.DOWNLOAD_URL = f"{self.BASE_URL}try_load_book.php"
        
        self.HEADERS = {
            "User-Agent": "Dalvik/2.1.0 (Linux; U; Android 10; SM-G960F Build/QP1A.190711.020)",
            "Accept-Language": "en-US",
            "Content-Type": "application/x-www-form-urlencoded",
            "Connection": "keep-alive"
        }
        
        self.user_id = "lzh6w8oo1ka8s7564o3mgeeun"
        self.version = "605"
        self.all_quests = None

    def init(self, user_id=None, version=None):
        if user_id:
            self.user_id = user_id
        else:
            self.user_id = "lzh6w8oo1ka8s7564o3mgeeun"
        
        if version:
            self.version = version
        else:
            self.version = "605"
        
        self.all_quests = None

    def _clean_json(self, text):
        text = re.sub(r'\x1b\[[0-9;]*[a-zA-Z]', '', text)
        text = re.sub(r'[\x00-\x08\x0b-\x0c\x0e-\x1f\x7f-\x9f]', '', text)
        text = text.replace('<s>n', '\\n')
        text = text.replace('<s>"', '\\"')
        return text

    def getQuests(self, count=None):
        if self.all_quests is None:
            payload = {
                "version": self.version,
                "userId": self.user_id,
                "name": "%"
            }
            
            try:
                r = requests.post(self.LIST_URL, data=payload, headers=self.HEADERS, timeout=30)
                r.encoding = 'utf-8'
                
                if r.status_code == 200 and len(r.text) > 10:
                    self.all_quests = r.json()
                else:
                    self.all_quests = []
                    
            except Exception:
                self.all_quests = []
        
        if count is None:
            return self.all_quests
        else:
            return self.all_quests[:count] if self.all_quests else []

    def getQuest(self, book_id):
        payload = {
            "version": self.version,
            "userId": self.user_id,
            "email": "Guest",
            "pass": "123",
            "id": str(book_id)
        }
        
        try:
            response = requests.post(
                self.DOWNLOAD_URL, 
                data=payload, 
                headers=self.HEADERS, 
                timeout=60,
                stream=True
            )
            response.encoding = 'utf-8'
            
            content_chunks = []
            for chunk in response.iter_content(chunk_size=8192, decode_unicode=True):
                if chunk:
                    content_chunks.append(chunk)
            
            content = ''.join(content_chunks).strip()
            
            if not content or content == "no":
                return None
            
            cleaned = self._clean_json(content)
            
            try:
                data = json.loads(cleaned)
                return json.dumps(data, ensure_ascii=False)
            except json.JSONDecodeError:
                return cleaned      
        except requests.Timeout:
            return None
        
        except Exception:
            return None