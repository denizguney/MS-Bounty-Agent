 Al - Powered Vulnerability Research Framework for Microsoft Ecosystem
 This project leverages the Microsoft AutoGen framework to create autonomous Al agents capable of identifying security flaws in software updates specifically targeting the Microsoft Security Response Center(MSRC) bug bounty scope
 Overview
 MS-Bounty-Agent is designed for professional security researchers(like me) to automate the intial reconnaissance and code analysis phases of bug hunting. It uses a multi agent system to 
 Analyze: new code patches for potential logic errors
 Scout: for exposed API endpoints in Azure Office365 environments
 Detect Privilege Escalation risks using autonomous reasoning 

 Tech Stack
 Framework: Microsoft AutoGen/CrewAl
 Langague: Python3.13+
 Target: Azure Microsoft Identitiy and MSRC Scope
 Environment: Kali Linux(Optimized for Virtual Environment)

 Installation
 To get this running in your own shop environment

 1.Clone the repository
 git clone https://github.com/YOUR_USERNAME/MS-Bounty-Agent.git
 cd MS-Bounty-Agent

 2.Set up the Virtual Environment(PEP 668 compliant)
 python3 -m ven venv 
 source venv/bin/activate

 Install dependencies
 pip install pyautogen requests

 
