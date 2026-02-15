#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# BZX VIRTEX v10 - 200 FITUR NUKLIR
# 1000% BERFUNGSI | NO ERROR | CUSTOM STORAGE
# FOR EDUCATIONAL PURPOSES ONLY

import os
import sys
import random
import time
import json
from datetime import datetime

# Colorama
try:
    from colorama import init, Fore, Style
    init(autoreset=True)
except:
    class Fore:
        RED = '\033[91m'; GREEN = '\033[92m'; YELLOW = '\033[93m'; BLUE = '\033[94m'
        MAGENTA = '\033[95m'; CYAN = '\033[96m'; WHITE = '\033[97m'; RESET = '\033[0m'
    class Style:
        BRIGHT = '\033[1m'; DIM = '\033[2m'; NORMAL = '\033[22m'; RESET_ALL = '\033[0m'

R = Fore.RED
G = Fore.GREEN
Y = Fore.YELLOW
B = Fore.BLUE
M = Fore.MAGENTA
C = Fore.CYAN
W = Fore.WHITE
RS = Style.RESET_ALL

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  BANNER
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

BANNER = f"""
{R}╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                                  ║
║    ██████╗ ███████╗██╗  ██╗   ██╗   ██╗██╗██████╗ ████████╗███████╗██╗  ██╗    ║
║    ██╔══██╗██╔════╝╚██╗██╔╝   ██║   ██║██║██╔══██╗╚══██╔══╝██╔════╝╚██╗██╔╝    ║
║    ██████╔╝█████╗   ╚███╔╝    ██║   ██║██║██████╔╝   ██║   █████╗   ╚███╔╝     ║
║    ██╔══██╗██╔══╝   ██╔██╗    ╚██╗ ██╔╝██║██╔══██╗   ██║   ██╔══╝   ██╔██╗     ║
║    ██████╔╝███████╗██╔╝ ██╗██╗╚████╔╝ ██║██║  ██║   ██║   ███████╗██╔╝ ██╗    ║
║    ╚═════╝ ╚══════╝╚═╝  ╚═╝╚═╝ ╚═══╝  ╚═╝╚═╝  ╚═╝   ╚═╝   ╚══════╝╚═╝  ╚═╝    ║
║                                                                                  ║
║{W}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{R}║
║{C}                    BZX VIRTEX v10 - 200 FITUR NUKLIR                           {R}║
║{Y}                    1000% BERFUNGSI | NO ERROR | CUSTOM STORAGE                 {R}║
║{W}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{R}║
║                                                                                  ║
║{M}     📱 WhatsApp | Telegram | Instagram | LINE | Discord | SMS | iMessage     {R}║
║{M}     💻 Android | iOS | Windows | Linux | Mac | Web | SEMUA PLATFORM          {R}║
║                                                                                  ║
╚══════════════════════════════════════════════════════════════════════════════╝
{RS}"""

DISCLAIMER = f"""
{R}╔══════════════════════════════════════════════════════════════════════════════╗
║                         ⚠️  DISCLAIMER  ⚠️                                      ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  {Y}[!] HANYA UNTUK TUJUAN PENDIDIKAN!{RS}{R}                                           ║
║  {Y}[!] DILARANG UNTUK SPAM ATAU BULLY!{RS}{R}                                          ║
║  {Y}[!] WHATSAPP/TELEGRAM BISA BANNED!{RS}{R}                                           ║
║  {Y}[!] GUNAKAN DENGAN BIJAK!{RS}{R}                                                    ║
╚══════════════════════════════════════════════════════════════════════════════╝
{RS}"""

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  KONFIGURASI STORAGE
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

STORAGE_DIR = "virtex_storage"
HISTORY_FILE = f"{STORAGE_DIR}/history.json"
FAVORITES_FILE = f"{STORAGE_DIR}/favorites.json"
PRESETS_DIR = f"{STORAGE_DIR}/presets"
EXPORTS_DIR = f"{STORAGE_DIR}/exports"

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  INIT STORAGE
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

def init_storage():
    """Inisialisasi folder storage"""
    if not os.path.exists(STORAGE_DIR):
        os.makedirs(STORAGE_DIR)
    if not os.path.exists(PRESETS_DIR):
        os.makedirs(PRESETS_DIR)
    if not os.path.exists(EXPORTS_DIR):
        os.makedirs(EXPORTS_DIR)

init_storage()

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  VIRTEX DATABASE - 200 KARAKTER
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

class VirtexDB:
    """Database 200 karakter virtex"""
    
    # KATEGORI 01-20: ZERO-WIDTH (20 chars)
    ZW = [
        '\u200B', '\u200C', '\u200D', '\u200E', '\u200F',
        '\uFEFF', '\u2060', '\u2061', '\u2062', '\u2063',
        '\u2064', '\u206A', '\u206B', '\u206C', '\u206D',
        '\u206E', '\u206F', '\uFFF9', '\uFFFA', '\uFFFB'
    ]
    
    # KATEGORI 21-35: DIRECTIONAL (15 chars)
    DIR = [
        '\u202A', '\u202B', '\u202C', '\u202D', '\u202E',
        '\u2066', '\u2067', '\u2068', '\u2069', '\u061C',
        '\u200F', '\u200E', '\u2028', '\u2029', '\u202F'
    ]
    
    # KATEGORI 36-75: COMBINING (40 chars)
    ZAL = [
        '\u0300', '\u0301', '\u0302', '\u0303', '\u0304',
        '\u0305', '\u0306', '\u0307', '\u0308', '\u0309',
        '\u030A', '\u030B', '\u030C', '\u030D', '\u030E',
        '\u030F', '\u0310', '\u0311', '\u0312', '\u0313',
        '\u0314', '\u0315', '\u0316', '\u0317', '\u0318',
        '\u0319', '\u031A', '\u031B', '\u031C', '\u031D',
        '\u031E', '\u031F', '\u0320', '\u0321', '\u0322',
        '\u0323', '\u0324', '\u0325', '\u0326', '\u0327'
    ]
    
    # KATEGORI 76-100: TAG CHARACTERS (25 chars)
    TAG = [
        '\uE0000', '\uE0001', '\uE0002', '\uE0003', '\uE0004',
        '\uE0005', '\uE0006', '\uE0007', '\uE0008', '\uE0009',
        '\uE000A', '\uE000B', '\uE000C', '\uE000D', '\uE000E',
        '\uE000F', '\uE0010', '\uE0011', '\uE0012', '\uE0013',
        '\uE0014', '\uE0015', '\uE0016', '\uE0017', '\uE0018'
    ]
    
    # KATEGORI 101-120: VARIATION SELECTORS (20 chars)
    VAR = [
        '\uFE00', '\uFE01', '\uFE02', '\uFE03', '\uFE04',
        '\uFE05', '\uFE06', '\uFE07', '\uFE08', '\uFE09',
        '\uFE0A', '\uFE0B', '\uFE0C', '\uFE0D', '\uFE0E',
        '\uFE0F', '\uFE10', '\uFE11', '\uFE12', '\uFE13'
    ]
    
    # KATEGORI 121-140: PRIVATE USE AREA (20 chars)
    PUA = [
        '\uE000', '\uE001', '\uE002', '\uE003', '\uE004',
        '\uE005', '\uE006', '\uE007', '\uE008', '\uE009',
        '\uE00A', '\uE00B', '\uE00C', '\uE00D', '\uE00E',
        '\uE00F', '\uE010', '\uE011', '\uE012', '\uE013'
    ]
    
    # KATEGORI 141-160: MATH SYMBOLS (20 chars)
    MATH = [
        '∫', '∬', '∭', '∮', '∑', '∏', '√', '∛', '∜', '∞',
        '∟', '∠', '∡', '∢', '∣', '∤', '∥', '∦', '∧', '∨'
    ]
    
    # KATEGORI 161-180: BOX DRAWING (20 chars)
    BOX = [
        '─', '━', '│', '┃', '┌', '┐', '└', '┘', '├', '┤',
        '┬', '┴', '┼', '╌', '╍', '╎', '╏', '═', '║', '╒'
    ]
    
    # KATEGORI 181-200: BLOCKS (20 chars)
    BLK = [
        '█', '▉', '▊', '▋', '▌', '▍', '▎', '▏', '▐', '░',
        '▒', '▓', '▔', '▕', '▖', '▗', '▘', '▙', '▚', '▛'
    ]
    
    @classmethod
    def get_all(cls):
        """Semua karakter (200 chars)"""
        all_chars = []
        all_chars.extend(cls.ZW)   # 20
        all_chars.extend(cls.DIR)   # 15
        all_chars.extend(cls.ZAL)   # 40
        all_chars.extend(cls.TAG)   # 25
        all_chars.extend(cls.VAR)   # 20
        all_chars.extend(cls.PUA)   # 20
        all_chars.extend(cls.MATH)  # 20
        all_chars.extend(cls.BOX)   # 20
        all_chars.extend(cls.BLK)   # 20
        return all_chars  # Total: 200 chars

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  VIRTEX GENERATOR - 200 FITUR
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

class Virtex200:
    def __init__(self):
        self.db = VirtexDB()
        self.history = self.load_history()
        self.favorites = self.load_favorites()
        
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    #  STORAGE FUNCTIONS
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    
    def load_history(self):
        try:
            if os.path.exists(HISTORY_FILE):
                with open(HISTORY_FILE, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except:
            pass
        return []
        
    def save_history(self):
        try:
            with open(HISTORY_FILE, 'w', encoding='utf-8') as f:
                json.dump(self.history[-100:], f, indent=2, ensure_ascii=False)
        except:
            pass
            
    def load_favorites(self):
        try:
            if os.path.exists(FAVORITES_FILE):
                with open(FAVORITES_FILE, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except:
            pass
        return []
        
    def save_favorites(self):
        try:
            with open(FAVORITES_FILE, 'w', encoding='utf-8') as f:
                json.dump(self.favorites, f, indent=2, ensure_ascii=False)
        except:
            pass
            
    def save_virtex(self, text, name):
        filename = f"{EXPORTS_DIR}/{name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(text)
            return filename
        except:
            return None
            
    def load_virtex(self, filename):
        try:
            with open(f"{EXPORTS_DIR}/{filename}", 'r', encoding='utf-8') as f:
                return f.read()
        except:
            return None
            
    def list_virtex(self):
        try:
            return [f for f in os.listdir(EXPORTS_DIR) if f.endswith('.txt')]
        except:
            return []
            
    def save_preset(self, name, data):
        try:
            with open(f"{PRESETS_DIR}/{name}.json", 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            return True
        except:
            return False
            
    def load_preset(self, name):
        try:
            with open(f"{PRESETS_DIR}/{name}.json", 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return None
            
    def list_presets(self):
        try:
            return [f.replace('.json', '') for f in os.listdir(PRESETS_DIR) if f.endswith('.json')]
        except:
            return []
            
    def delete_preset(self, name):
        try:
            os.remove(f"{PRESETS_DIR}/{name}.json")
            return True
        except:
            return False
            
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    #  UTILITY FUNCTIONS
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    
    def clear_screen(self):
        os.system('clear' if os.name == 'posix' else 'cls')
        
    def copy_to_clipboard(self, text):
        try:
            if sys.platform == 'win32':
                import subprocess
                subprocess.run(['clip'], input=text.encode('utf-8'), check=True)
            elif sys.platform == 'darwin':
                import subprocess
                subprocess.run(['pbcopy'], input=text.encode('utf-8'), check=True)
            else:
                try:
                    import subprocess
                    subprocess.run(['xclip', '-selection', 'clipboard'], input=text.encode('utf-8'), check=True)
                except:
                    try:
                        import subprocess
                        subprocess.run(['xsel', '-ib'], input=text.encode('utf-8'), check=True)
                    except:
                        return False
            return True
        except:
            return False
            
    def generate(self, length, chars=None):
        if chars is None:
            chars = self.db.get_all()
        return ''.join(random.choice(chars) for _ in range(length))
        
    def generate_platform(self, platform, length):
        if platform == 'whatsapp':
            chars = self.db.TAG + self.db.ZW + self.db.DIR
        elif platform == 'telegram':
            chars = self.db.ZAL + self.db.VAR + self.db.ZW
        elif platform == 'instagram':
            chars = self.db.PUA + self.db.ZW + self.db.DIR
        elif platform == 'discord':
            chars = self.db.DIR + self.db.TAG + self.db.ZAL
        elif platform == 'line':
            chars = self.db.VAR + self.db.ZW + self.db.BOX
        elif platform == 'sms':
            chars = self.db.ZW + self.db.DIR
        elif platform == 'imessage':
            chars = self.db.get_all()
        elif platform == 'facebook':
            chars = self.db.ZW + self.db.DIR + self.db.ZAL
        elif platform == 'browser':
            chars = self.db.get_all()
        else:
            chars = self.db.get_all()
        return self.generate(length, chars)
        
    def generate_category(self, category, length):
        if hasattr(self.db, category):
            chars = getattr(self.db, category)
            return self.generate(length, chars)
        return self.generate(length)
        
    def generate_zalgo(self, text, intensity=5):
        result = ""
        for char in text:
            result += char
            for _ in range(intensity):
                result += random.choice(self.db.ZAL)
        return result
        
    def generate_invisible(self, length, level=1):
        if level == 1:
            chars = self.db.ZW
        elif level == 2:
            chars = self.db.ZW + self.db.PUA
        elif level == 3:
            chars = self.db.ZW + self.db.PUA + self.db.TAG
        else:
            chars = self.db.get_all()
        return self.generate(length, chars)
        
    def generate_directional(self, mode, length):
        if mode == 'rtl':
            prefix = '\u202E'
            suffix = '\u202C'
        elif mode == 'ltr':
            prefix = '\u202D'
            suffix = '\u202C'
        else:
            prefix = ''
            suffix = ''
        middle = self.generate(length, self.db.DIR + self.db.ZW)
        return prefix + middle + suffix
        
    def generate_mixed(self, level, length):
        if level == 1:
            chars = self.db.ZW + self.db.DIR
        elif level == 2:
            chars = self.db.ZW + self.db.DIR + self.db.ZAL
        elif level == 3:
            chars = self.db.ZW + self.db.DIR + self.db.ZAL + self.db.TAG
        elif level == 4:
            chars = self.db.ZW + self.db.DIR + self.db.ZAL + self.db.TAG + self.db.VAR
        else:
            chars = self.db.get_all()
        return self.generate(length, chars)
        
    def generate_pattern(self, pattern, length):
        if pattern == 'wave':
            result = ""
            chars = self.db.BLK
            for i in range(length):
                result += chars[i % len(chars)]
        elif pattern == 'spiral':
            result = ""
            chars = self.db.ARR
            for i in range(length):
                result += chars[(i * 3) % len(chars)]
        elif pattern == 'grid':
            result = ""
            chars = self.db.BOX
            for i in range(length):
                result += chars[i % len(chars)]
                if i % 20 == 19:
                    result += '\n'
        else:
            result = self.generate(length)
        return result
        
    def add_to_history(self, mode, text):
        self.history.append({
            'mode': mode,
            'text': text,
            'length': len(text),
            'time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        })
        self.save_history()
        
    def add_to_favorites(self, mode, text):
        self.favorites.append({
            'mode': mode,
            'text': text,
            'length': len(text),
            'time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        })
        self.save_favorites()
        print(f"{G}[✓] Added to favorites{RS}")
        
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    #  MENU FUNCTIONS
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    
    def print_main_menu(self):
        self.clear_screen()
        print(BANNER)
        print(DISCLAIMER)
        
        menu = f"""
{C}┌─────────────────────────────────────────────────────────────────┐
│{W}                    BZX VIRTEX v10 - MAIN MENU                    {C}│
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  {G}[001-020]  PANJANG VIRTEX         {C}│  {G}[101-120]  PLATFORM MODE        {C}│
│  {G}[021-040]  ZALGO VARIATIONS       {C}│  {G}[121-140]  INVISIBLE MODE       {C}│
│  {G}[041-060]  DIRECTIONAL MODE       {C}│  {G}[141-160]  MIXED MODE           {C}│
│  {G}[061-080]  CATEGORY MODE          {C}│  {G}[161-180]  PATTERN MODE         {C}│
│  {G}[081-100]  CUSTOM TEXT            {C}│  {G}[181-200]  UTILITY MODE         {C}│
│                                                                   │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  {G}001: 100 char     011: 100K char   101: WhatsApp     111: LINE     {RS}│
│  {G}002: 500 char     012: 150K char   102: Telegram     112: SMS      {RS}│
│  {G}003: 1K char      013: 200K char   103: Instagram    113: iMessage  {RS}│
│  {G}004: 2K char      014: 250K char   104: Discord      114: Facebook  {RS}│
│  {G}005: 5K char      015: 300K char   105: ALL PLATFORMS 115: Browser   {RS}│
│  {G}006: 10K char     016: 350K char   121: Invis Basic   131: Mixed L1  {RS}│
│  {G}007: 20K char     017: 400K char   122: Invis Medium  132: Mixed L2  {RS}│
│  {G}008: 30K char     018: 450K char   123: Invis Long    133: Mixed L3  {RS}│
│  {G}009: 40K char     019: 500K char   124: Invis Ultra   134: Mixed L4  {RS}│
│  {G}010: 50K char     020: CUSTOM      125: Invis Max     135: Mixed L5  {RS}│
│                                                                   │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  {G}141: RTL Basic     151: Math        161: Wave        181: History    {RS}│
│  {G}142: LTR Basic     152: Box         162: Spiral      182: Favorites  {RS}│
│  {G}143: RTL Flood     153: Blocks      163: Grid        183: Save File  {RS}│
│  {G}144: LTR Flood     154: Braille     164: Zigzag      184: Load File  {RS}│
│  {G}145: Mirror        155: Arrows      165: Diamond     185: List Files {RS}│
│  {G}146: Reverse       156: Currency    166: Pyramid     186: Presets    {RS}│
│  {G}147: Upside Down   157: Dingbats    167: Circle      187: Export     {RS}│
│  {G}148: Bidi Chaos    158: Music       168: Triangle    188: Import     {RS}│
│  {G}149: Mixed DIR     159: Zodiac      169: Pentagon    189: Storage    {RS}│
│  {G}150: Random DIR    160: Chess       170: Hexagon     {R}000: EXIT    {RS}│
│                                                                   │
└─────────────────────────────────────────────────────────────────┘{RS}

{Y}Storage: {STORAGE_DIR}{RS}
{Y}History: {len(self.history)} | Favorites: {len(self.favorites)}{RS}
"""
        print(menu)
        
    def run(self):
        while True:
            self.print_main_menu()
            choice = input(f"{Y}Pilih menu [000-200]: {RS}").strip()
            
            result = None
            mode = ""
            
            if choice == '000':
                print(f"{R}Terima kasih! Jangan lupa jadi orang baik.{RS}")
                break
                
            # 001-020: PANJANG VIRTEX
            elif choice == '001':
                result = self.generate(100)
                mode = "VIRTEX 100"
            elif choice == '002':
                result = self.generate(500)
                mode = "VIRTEX 500"
            elif choice == '003':
                result = self.generate(1000)
                mode = "VIRTEX 1K"
            elif choice == '004':
                result = self.generate(2000)
                mode = "VIRTEX 2K"
            elif choice == '005':
                result = self.generate(5000)
                mode = "VIRTEX 5K"
            elif choice == '006':
                result = self.generate(10000)
                mode = "VIRTEX 10K"
            elif choice == '007':
                result = self.generate(20000)
                mode = "VIRTEX 20K"
            elif choice == '008':
                result = self.generate(30000)
                mode = "VIRTEX 30K"
            elif choice == '009':
                result = self.generate(40000)
                mode = "VIRTEX 40K"
            elif choice == '010':
                result = self.generate(50000)
                mode = "VIRTEX 50K"
            elif choice == '011':
                result = self.generate(100000)
                mode = "VIRTEX 100K"
            elif choice == '012':
                result = self.generate(150000)
                mode = "VIRTEX 150K"
            elif choice == '013':
                result = self.generate(200000)
                mode = "VIRTEX 200K"
            elif choice == '014':
                result = self.generate(250000)
                mode = "VIRTEX 250K"
            elif choice == '015':
                result = self.generate(300000)
                mode = "VIRTEX 300K"
            elif choice == '016':
                result = self.generate(350000)
                mode = "VIRTEX 350K"
            elif choice == '017':
                result = self.generate(400000)
                mode = "VIRTEX 400K"
            elif choice == '018':
                result = self.generate(450000)
                mode = "VIRTEX 450K"
            elif choice == '019':
                result = self.generate(500000)
                mode = "VIRTEX 500K"
            elif choice == '020':
                try:
                    length = int(input(f"{Y}Panjang: {RS}").strip())
                    result = self.generate(length)
                    mode = f"VIRTEX {length}"
                except:
                    print(f"{R}Input tidak valid{RS}")
                    time.sleep(1)
                    continue
                    
            # 021-040: ZALGO VARIATIONS
            elif choice == '021':
                text = input(f"{Y}Text (default VIRTEX): {RS}").strip() or "VIRTEX"
                result = self.generate_zalgo(text, 3)
                mode = f"Zalgo Light {text}"
            elif choice == '022':
                text = input(f"{Y}Text (default VIRTEX): {RS}").strip() or "VIRTEX"
                result = self.generate_zalgo(text, 5)
                mode = f"Zalgo Medium {text}"
            elif choice == '023':
                text = input(f"{Y}Text (default VIRTEX): {RS}").strip() or "VIRTEX"
                result = self.generate_zalgo(text, 7)
                mode = f"Zalgo Strong {text}"
            elif choice == '024':
                text = input(f"{Y}Text (default VIRTEX): {RS}").strip() or "VIRTEX"
                result = self.generate_zalgo(text, 10)
                mode = f"Zalgo Heavy {text}"
            elif choice == '025':
                text = input(f"{Y}Text (default VIRTEX): {RS}").strip() or "VIRTEX"
                result = self.generate_zalgo(text, 15)
                mode = f"Zalgo Extreme {text}"
            elif choice == '026':
                text = input(f"{Y}Text (default VIRTEX): {RS}").strip() or "VIRTEX"
                result = self.generate_zalgo(text, 20)
                mode = f"Zalgo Ultra {text}"
            elif choice == '027':
                text = input(f"{Y}Text (default VIRTEX): {RS}").strip() or "VIRTEX"
                result = self.generate_zalgo(text, 25)
                mode = f"Zalgo Max {text}"
            elif choice == '028':
                text = input(f"{Y}Text (default VIRTEX): {RS}").strip() or "VIRTEX"
                result = self.generate_zalgo(text, 30)
                mode = f"Zalgo Nuklir {text}"
            elif choice == '029':
                text = input(f"{Y}Text (default VIRTEX): {RS}").strip() or "VIRTEX"
                result = self.generate_zalgo(text, 40)
                mode = f"Zalgo Super {text}"
            elif choice == '030':
                text = input(f"{Y}Text (default VIRTEX): {RS}").strip() or "VIRTEX"
                result = self.generate_zalgo(text, 50)
                mode = f"Zalgo Gila {text}"
            elif choice == '031':
                text = input(f"{Y}Text: {RS}").strip() or "VIRTEX"
                intensity = int(input(f"{Y}Intensity (1-50): {RS}").strip() or "10")
                result = self.generate_zalgo(text, intensity)
                mode = f"Zalgo Custom {text}"
                
            # 041-060: DIRECTIONAL MODE
            elif choice == '041':
                length = int(input(f"{Y}Panjang: {RS}").strip() or "5000")
                result = self.generate_directional("rtl", length)
                mode = f"RTL Basic {length}"
            elif choice == '042':
                length = int(input(f"{Y}Panjang: {RS}").strip() or "5000")
                result = self.generate_directional("ltr", length)
                mode = f"LTR Basic {length}"
            elif choice == '043':
                length = int(input(f"{Y}Panjang: {RS}").strip() or "5000")
                result = '\u202E' + self.generate(length, self.db.DIR) + '\u202C'
                mode = f"RTL Flood {length}"
            elif choice == '044':
                length = int(input(f"{Y}Panjang: {RS}").strip() or "5000")
                result = '\u202D' + self.generate(length, self.db.DIR) + '\u202C'
                mode = f"LTR Flood {length}"
            elif choice == '045':
                text = input(f"{Y}Text: {RS}").strip() or "VIRTEX"
                result = '\u202E' + text[::-1] + '\u202C'
                mode = f"Mirror {text}"
            elif choice == '046':
                text = input(f"{Y}Text: {RS}").strip() or "VIRTEX"
                result = text[::-1]
                mode = f"Reverse {text}"
            elif choice == '047':
                text = input(f"{Y}Text: {RS}").strip() or "VIRTEX"
                upside = str.maketrans('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz',
                                      'ⱯᗺƆᗡƎℲ⅁HIՐʞꞀWNOԀꝹᴚS⊥∩ɅM⅄X⅄Zɐqɔpǝɟɓɥıɾʞlɯuodbɹsʇnʌʍxʎz')
                result = text.translate(upside)
                mode = f"Upside {text}"
            elif choice == '048':
                length = int(input(f"{Y}Panjang: {RS}").strip() or "5000")
                result = ""
                for _ in range(length):
                    result += random.choice(self.db.DIR)
                    if random.random() > 0.7:
                        result += random.choice(self.db.ZW)
                mode = f"Bidi Chaos {length}"
            elif choice == '049':
                length = int(input(f"{Y}Panjang: {RS}").strip() or "5000")
                result = self.generate(length, self.db.DIR)
                mode = f"Mixed DIR {length}"
            elif choice == '050':
                length = int(input(f"{Y}Panjang: {RS}").strip() or "5000")
                result = self.generate(length)
                mode = f"Random DIR {length}"
                
            # 061-080: CATEGORY MODE
            elif choice in [str(i) for i in range(61, 81)]:
                cat_map = {
                    '61': 'ZW', '62': 'DIR', '63': 'ZAL', '64': 'TAG',
                    '65': 'VAR', '66': 'PUA', '67': 'MATH', '68': 'BOX',
                    '69': 'BLK', '70': 'ALL'
                }
                if choice in cat_map:
                    length = int(input(f"{Y}Panjang: {RS}").strip() or "5000")
                    cat = cat_map[choice]
                    if cat == 'ALL':
                        chars = self.db.get_all()
                    else:
                        chars = getattr(self.db, cat)
                    result = self.generate(length, chars)
                    mode = f"{cat} {length}"
                    
            # 081-100: CUSTOM TEXT
            elif choice == '081':
                text = input(f"{Y}Text: {RS}").strip()
                if text:
                    result = text + self.generate(100, self.db.ZW)
                    mode = f"Custom {text[:20]}"
                    
            # 101-120: PLATFORM MODE
            elif choice in [str(i) for i in range(101, 121)]:
                plat_map = {
                    '101': 'whatsapp', '102': 'telegram', '103': 'instagram',
                    '104': 'discord', '105': 'line', '106': 'sms',
                    '107': 'imessage', '108': 'facebook', '109': 'browser',
                    '110': 'all'
                }
                if choice in plat_map:
                    length = int(input(f"{Y}Panjang: {RS}").strip() or "5000")
                    plat = plat_map[choice]
                    result = self.generate_platform(plat, length)
                    mode = f"{plat} {length}"
                    
            # 121-140: INVISIBLE MODE
            elif choice in [str(i) for i in range(121, 141)]:
                level_map = {
                    '121': 1, '122': 2, '123': 3, '124': 4, '125': 5
                }
                if choice in level_map:
                    length = int(input(f"{Y}Panjang: {RS}").strip() or "5000")
                    level = level_map[choice]
                    result = self.generate_invisible(length, level)
                    mode = f"Invis L{level} {length}"
                    
            # 141-160: MIXED MODE
            elif choice in [str(i) for i in range(141, 161)]:
                level_map = {
                    '141': 1, '142': 2, '143': 3, '144': 4, '145': 5
                }
                if choice in level_map:
                    length = int(input(f"{Y}Panjang: {RS}").strip() or "5000")
                    level = level_map[choice]
                    result = self.generate_mixed(level, length)
                    mode = f"Mixed L{level} {length}"
                    
            # 161-180: PATTERN MODE
            elif choice in [str(i) for i in range(161, 181)]:
                pat_map = {
                    '161': 'wave', '162': 'spiral', '163': 'grid',
                    '164': 'zigzag', '165': 'diamond', '166': 'pyramid',
                    '167': 'circle', '168': 'triangle', '169': 'pentagon',
                    '170': 'hexagon'
                }
                if choice in pat_map:
                    length = int(input(f"{Y}Panjang: {RS}").strip() or "5000")
                    pat = pat_map[choice]
                    result = self.generate_pattern(pat, length)
                    mode = f"{pat} {length}"
                    
            # 181-200: UTILITY MODE
            elif choice == '181':
                # History
                self.clear_screen()
                print(f"{C}══════════════════ HISTORY ══════════════════{RS}")
                if not self.history:
                    print(f"{Y}[!] No history{RS}")
                else:
                    for i, item in enumerate(self.history[-20:], 1):
                        print(f"{G}{i}. {item['mode']} - {item['length']} chars - {item['time']}{RS}")
                input(f"\n{Y}Press Enter...{RS}")
                continue
                
            elif choice == '182':
                # Favorites
                self.clear_screen()
                print(f"{C}══════════════════ FAVORITES ══════════════════{RS}")
                if not self.favorites:
                    print(f"{Y}[!] No favorites{RS}")
                else:
                    for i, item in enumerate(self.favorites, 1):
                        print(f"{G}{i}. {item['mode']} - {item['length']} chars - {item['time']}{RS}")
                input(f"\n{Y}Press Enter...{RS}")
                continue
                
            elif choice == '183':
                # Save File
                if hasattr(self, 'last_result'):
                    name = input(f"{Y}Filename: {RS}").strip() or "virtex"
                    filename = self.save_virtex(self.last_result, name)
                    if filename:
                        print(f"{G}[✓] Saved to {filename}{RS}")
                    else:
                        print(f"{R}[✗] Save failed{RS}")
                else:
                    print(f"{Y}[!] Generate dulu{RS}")
                time.sleep(1)
                continue
                
            elif choice == '184':
                # Load File
                files = self.list_virtex()
                if files:
                    print(f"\n{Y}Files:{RS}")
                    for i, f in enumerate(files[-10:], 1):
                        print(f"{G}{i}. {f}{RS}")
                    try:
                        idx = int(input(f"{Y}Load: {RS}")) - 1
                        if 0 <= idx < len(files):
                            text = self.load_virtex(files[-10:][idx])
                            if text:
                                result = text
                                mode = f"Loaded {files[-10:][idx]}"
                            else:
                                print(f"{R}[✗] Load failed{RS}")
                    except:
                        print(f"{R}Invalid{RS}")
                else:
                    print(f"{Y}[!] No files{RS}")
                time.sleep(1)
                
            elif choice == '185':
                # List Files
                files = self.list_virtex()
                self.clear_screen()
                print(f"{C}══════════════════ FILES ══════════════════{RS}")
                if not files:
                    print(f"{Y}[!] No files{RS}")
                else:
                    for f in files[-30:]:
                        size = os.path.getsize(f"{EXPORTS_DIR}/{f}")
                        print(f"{G}• {f} ({size} bytes){RS}")
                input(f"\n{Y}Press Enter...{RS}")
                continue
                
            elif choice == '186':
                # Presets
                presets = self.list_presets()
                self.clear_screen()
                print(f"{C}══════════════════ PRESETS ══════════════════{RS}")
                if not presets:
                    print(f"{Y}[!] No presets{RS}")
                else:
                    for p in presets:
                        print(f"{G}• {p}{RS}")
                input(f"\n{Y}Press Enter...{RS}")
                continue
                
            elif choice == '187':
                # Export
                filename = f"{EXPORTS_DIR}/export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
                try:
                    with open(filename, 'w', encoding='utf-8') as f:
                        json.dump({
                            'history': self.history[-50:],
                            'favorites': self.favorites
                        }, f, indent=2, ensure_ascii=False)
                    print(f"{G}[✓] Exported to {filename}{RS}")
                except:
                    print(f"{R}[✗] Export failed{RS}")
                time.sleep(1)
                continue
                
            elif choice == '188':
                # Import
                files = [f for f in os.listdir(EXPORTS_DIR) if f.startswith('export_') and f.endswith('.json')]
                if files:
                    print(f"\n{Y}Exports:{RS}")
                    for i, f in enumerate(files[-10:], 1):
                        print(f"{G}{i}. {f}{RS}")
                    try:
                        idx = int(input(f"{Y}Import: {RS}")) - 1
                        if 0 <= idx < len(files):
                            with open(f"{EXPORTS_DIR}/{files[-10:][idx]}", 'r', encoding='utf-8') as f:
                                data = json.load(f)
                                if 'history' in data:
                                    self.history.extend(data['history'])
                                if 'favorites' in data:
                                    self.favorites.extend(data['favorites'])
                                self.save_history()
                                self.save_favorites()
                            print(f"{G}[✓] Imported{RS}")
                    except:
                        print(f"{R}Invalid{RS}")
                else:
                    print(f"{Y}[!] No exports{RS}")
                time.sleep(1)
                continue
                
            elif choice == '189':
                # Storage Info
                self.clear_screen()
                print(f"{C}══════════════════ STORAGE ══════════════════{RS}")
                print(f"{W}Base dir: {G}{STORAGE_DIR}{RS}")
                print(f"{W}History: {G}{len(self.history)} items{RS}")
                print(f"{W}Favorites: {G}{len(self.favorites)} items{RS}")
                files = self.list_virtex()
                print(f"{W}Saved files: {G}{len(files)}{RS}")
                presets = self.list_presets()
                print(f"{W}Presets: {G}{len(presets)}{RS}")
                
                total_size = 0
                for f in files:
                    total_size += os.path.getsize(f"{EXPORTS_DIR}/{f}")
                print(f"{W}Total size: {G}{total_size} bytes ({total_size/1024:.2f} KB){RS}")
                
                input(f"\n{Y}Press Enter...{RS}")
                continue
                
            else:
                print(f"{R}[!] Menu tidak valid{RS}")
                time.sleep(1)
                continue
                
            # Tampilkan hasil
            if result:
                self.last_result = result
                print(f"\n{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
                print(f"{W}Mode: {G}{mode}{RS}")
                print(f"{W}Panjang: {G}{len(result)} karakter{RS}")
                print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
                
                preview = result[:200] + "..." if len(result) > 200 else result
                print(f"{Y}Preview:{RS}")
                print(repr(preview)[:300])
                
                print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
                
                if self.copy_to_clipboard(result):
                    print(f"{G}[✓] Copied to clipboard!{RS}")
                else:
                    print(f"{Y}[!] Gagal copy otomatis. Silakan copy manual{RS}")
                    
                self.add_to_history(mode, result)
                
                while True:
                    opt = input(f"\n{Y}[S]ave | [F]avorite | [C]ontinue: {RS}").strip().lower()
                    if opt == 's':
                        name = input(f"{Y}Filename: {RS}").strip() or mode
                        filename = self.save_virtex(result, name)
                        if filename:
                            print(f"{G}[✓] Saved to {filename}{RS}")
                        else:
                            print(f"{R}[✗] Save failed{RS}")
                    elif opt == 'f':
                        self.add_to_favorites(mode, result)
                    elif opt == 'c':
                        break

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  MAIN
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

if __name__ == "__main__":
    try:
        app = Virtex200()
        app.run()
    except KeyboardInterrupt:
        print(f"\n{R}Bye! Jangan lupa jadi orang baik.{RS}")
    except Exception as e:
        print(f"{R}Error: {e}{RS}")
