import autogen

# 1. Ajanların Konfigürasyonu (Buraya kendi API anahtarını ekleyeceksin)
config_list = [
    {
        "model": "gpt-4", # Veya kullandığın başka bir model
        "api_key": "YOUR_API_KEY_HERE"
    }
]

# 2. "Researcher" Ajanı: Zafiyetleri bulan uzman
researcher = autogen.AssistantAgent(
    name="Security_Researcher",
    llm_config={"config_list": config_list},
    system_message="Sen kıdemli bir Microsoft MSRC araştırmacısısın. Görevin, verilen kod parçalarındaki mantık hatalarını ve yetki yükseltme (Privilege Escalation) açıklarını bulmaktır."
)

# 3. "User Proxy" Ajanı: Senin dükkandaki temsilcin
user_proxy = autogen.UserProxyAgent(
    name="Deniz_The_Hunter",
    human_input_mode="NEVER",
    max_consecutive_auto_reply=3,
    is_termination_msg=lambda x: x.get("content", "").rstrip().endswith("TERMINATE"),
    code_execution_config={"work_dir": "coding", "use_docker": False}
)

# 4. Görev Başlasın!
task = """
Aşağıdaki Microsoft Azure API güncelleme kodunu incele:
'def update_user_role(admin_id, target_user_id, new_role):
    # Kritik: admin_id kontrolü yapılmadan rol güncelleniyor
    database.execute(f"UPDATE roles SET role='{new_role}' WHERE uid='{target_user_id}'")'
Bu kodda bir SQL Injection veya Yetkisiz Erişim var mı? Analiz et.
"""

user_proxy.initiate_chat(researcher, message=task)