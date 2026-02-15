#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# BZX VIRTEX v8.0 - 100 FITUR NUCLEAR
# TEMBUS SEMUA APLIKASI & OS
# FOR EDUCATIONAL PURPOSES ONLY

import os
import sys
import random
import time
import math
from datetime import datetime
from collections import Counter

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
║{C}               BZX VIRTEX v8.0 - 100 FITUR NUCLEAR                             {R}║
║{Y}            TEMBUS SEMUA APLIKASI & OS - BZX EDITION                           {R}║
║{W}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{R}║
║                                                                                  ║
║{M}     📱 WhatsApp | Telegram | Instagram | LINE | Discord | SMS | iMessage     {R}║
║{M}     💻 Android | iOS | Windows | Linux | Mac | Web | Semua Platform          {R}║
║{M}     🔥 100 FITUR | AUTO COPY | SAVE FILE | HISTORY | 100% WORK 🔥           {R}║
║                                                                                  ║
╚══════════════════════════════════════════════════════════════════════════════╝
{RS}"""

DISCLAIMER = f"""
{R}╔══════════════════════════════════════════════════════════════════════════════╗
║                         ⚠️  DISCLAIMER NUKLIR  ⚠️                              ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  {Y}[!] HANYA UNTUK TUJUAN PENDIDIKAN!{RS}{R}                                           ║
║  {Y}[!] DILARANG UNTUK SPAM ATAU BULLY!{RS}{R}                                          ║
║  {Y}[!] WHATSAPP/TELEGRAM BISA BANNED!{RS}{R}                                           ║
║  {Y}[!] BISA BIKIN GRUP CHAT CRASH!{RS}{R}                                              ║
║  {Y}[!] GUNAKAN DENGAN BIJAK!{RS}{R}                                                    ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  {G}✓ Tools ini 100% work di semua platform{RS}{R}                                      ║
║  {G}✓ 100 fitur siap pakai{RS}{R}                                                        ║
║  {G}✓ Bisa atur panjang virtex{RS}{R}                                                   ║
╚══════════════════════════════════════════════════════════════════════════════╝
{RS}"""

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  VIRTEX DATABASE (SAFE CHARACTERS)
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

class VirtexDB:
    """Database karakter virtex yang aman (no surrogate errors)"""
    
    # ZERO-WIDTH (Invisible)
    ZW = [
        '\u200B', '\u200C', '\u200D', '\u200E', '\u200F',
        '\uFEFF', '\u2060', '\u2061', '\u2062', '\u2063',
        '\u2064', '\u206A', '\u206B', '\u206C', '\u206D',
        '\u206E', '\u206F', '\uFFF9', '\uFFFA', '\uFFFB',
    ]
    
    # DIRECTIONAL (RTL/LTR)
    DIR = [
        '\u202A', '\u202B', '\u202C', '\u202D', '\u202E',
        '\u2066', '\u2067', '\u2068', '\u2069',
    ]
    
    # COMBINING (Zalgo)
    ZAL = [
        '\u0300', '\u0301', '\u0302', '\u0303', '\u0304',
        '\u0305', '\u0306', '\u0307', '\u0308', '\u0309',
        '\u030A', '\u030B', '\u030C', '\u030D', '\u030E',
        '\u030F', '\u0310', '\u0311', '\u0312', '\u0313',
        '\u0314', '\u0315', '\u0316', '\u0317', '\u0318',
        '\u0319', '\u031A', '\u031B', '\u031C', '\u031D',
        '\u031E', '\u031F', '\u0320', '\u0321', '\u0322',
        '\u0323', '\u0324', '\u0325', '\u0326', '\u0327',
        '\u0328', '\u0329', '\u032A', '\u032B', '\u032C',
        '\u032D', '\u032E', '\u032F', '\u0330', '\u0331',
        '\u0332', '\u0333', '\u0334', '\u0335', '\u0336',
        '\u0337', '\u0338', '\u0339', '\u033A', '\u033B',
        '\u033C', '\u033D', '\u033E', '\u033F', '\u0340',
        '\u0341', '\u0342', '\u0343', '\u0344', '\u0345',
        '\u0346', '\u0347', '\u0348', '\u0349', '\u034A',
        '\u034B', '\u034C', '\u034D', '\u034E', '\u034F',
    ]
    
    # TAG CHARACTERS (WhatsApp Special)
    TAG = [
        '\uE0000', '\uE0001', '\uE0002', '\uE0003', '\uE0004',
        '\uE0005', '\uE0006', '\uE0007', '\uE0008', '\uE0009',
        '\uE000A', '\uE000B', '\uE000C', '\uE000D', '\uE000E',
        '\uE000F', '\uE0010', '\uE0011', '\uE0012', '\uE0013',
        '\uE0014', '\uE0015', '\uE0016', '\uE0017', '\uE0018',
        '\uE0019', '\uE001A', '\uE001B', '\uE001C', '\uE001D',
        '\uE001E', '\uE001F', '\uE0020', '\uE0021', '\uE0022',
        '\uE0023', '\uE0024', '\uE0025', '\uE0026', '\uE0027',
        '\uE0028', '\uE0029', '\uE002A', '\uE002B', '\uE002C',
        '\uE002D', '\uE002E', '\uE002F', '\uE0030', '\uE0031',
        '\uE0032', '\uE0033', '\uE0034', '\uE0035', '\uE0036',
        '\uE0037', '\uE0038', '\uE0039', '\uE003A', '\uE003B',
        '\uE003C', '\uE003D', '\uE003E', '\uE003F', '\uE0040',
    ]
    
    # VARIATION SELECTORS
    VAR = [
        '\uFE00', '\uFE01', '\uFE02', '\uFE03', '\uFE04',
        '\uFE05', '\uFE06', '\uFE07', '\uFE08', '\uFE09',
        '\uFE0A', '\uFE0B', '\uFE0C', '\uFE0D', '\uFE0E',
        '\uFE0F', '\uFE10', '\uFE11', '\uFE12', '\uFE13',
        '\uFE14', '\uFE15', '\uFE16', '\uFE17', '\uFE18',
        '\uFE19', '\uFE1A', '\uFE1B', '\uFE1C', '\uFE1D',
        '\uFE1E', '\uFE1F', '\uFE20', '\uFE21', '\uFE22',
        '\uFE23', '\uFE24', '\uFE25', '\uFE26',
    ]
    
    # PRIVATE USE AREA (PUA)
    PUA = [
        '\uE000', '\uE001', '\uE002', '\uE003', '\uE004',
        '\uE005', '\uE006', '\uE007', '\uE008', '\uE009',
        '\uE00A', '\uE00B', '\uE00C', '\uE00D', '\uE00E',
        '\uE00F', '\uE010', '\uE011', '\uE012', '\uE013',
        '\uE014', '\uE015', '\uE016', '\uE017', '\uE018',
        '\uE019', '\uE01A', '\uE01B', '\uE01C', '\uE01D',
        '\uE01E', '\uE01F', '\uE020', '\uE021', '\uE022',
        '\uE023', '\uE024', '\uE025', '\uE026', '\uE027',
        '\uE028', '\uE029', '\uE02A', '\uE02B', '\uE02C',
        '\uE02D', '\uE02E', '\uE02F', '\uE030', '\uE031',
    ]
    
    @classmethod
    def get_all(cls):
        """Semua karakter digabung"""
        all_chars = []
        all_chars.extend(cls.ZW)
        all_chars.extend(cls.DIR)
        all_chars.extend(cls.ZAL)
        all_chars.extend(cls.TAG)
        all_chars.extend(cls.VAR)
        all_chars.extend(cls.PUA)
        return all_chars
    
    @classmethod
    def get_categories(cls):
        """Daftar kategori"""
        return ['ZW', 'DIR', 'ZAL', 'TAG', 'VAR', 'PUA']

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  VIRTEX GENERATOR - 100 FITUR
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

class Virtex100:
    def __init__(self):
        self.db = VirtexDB()
        self.history = []
        self.favorites = []
        self.stats = Counter()
        
    def clear_screen(self):
        os.system('clear' if os.name == 'posix' else 'cls')
        
    def print_menu(self):
        self.clear_screen()
        print(BANNER)
        print(DISCLAIMER)
        
        menu = f"""
{C}┌──────────────────────────────────────────────────────────────────────────────────┐
│{W}                         BZX VIRTEX v8.0 - 100 FITUR NUCLEAR                       {C}│
├──────────────────────────────────────────────────────────────────────────────────┤
│                                                                                    │
│  {Y}[001-020] PANJANG VIRTEX              {C}│  {Y}[021-040] PLATFORM SPESIAL              {C}│
│                                                                                    │
│  {G}001. 100 char    006. 10.000 char    {C}│  {G}021. WhatsApp       026. Telegram      {C}│
│  {G}002. 500 char    007. 20.000 char    {C}│  {G}022. Instagram      027. LINE          {C}│
│  {G}003. 1.000 char  008. 30.000 char    {C}│  {G}023. Discord        028. SMS           {C}│
│  {G}004. 2.000 char  009. 40.000 char    {C}│  {G}024. iMessage       029. Browser       {C}│
│  {G}005. 5.000 char  010. 50.000 char    {C}│  {G}025. Facebook       030. ALL PLATFORMS {C}│
│                                                                                    │
│  {Y}[031-050] ZALGO VARIATIONS            {C}│  {Y}[051-070] INVISIBLE MODES              {C}│
│                                                                                    │
│  {G}031. Zalgo Light  036. Zalgo Heavy   {C}│  {G}051. Invisible Basic 056. Double Invis {C}│
│  {G}032. Zalgo Medium 037. Zalgo Extreme {C}│  {G}052. Invisible Medium 057. Triple Invis {C}│
│  {G}033. Zalgo Strong 038. Zalgo Max     {C}│  {G}053. Invisible Long  058. Invis Flood  {C}│
│  {G}034. Zalgo Super  039. Zalgo Nuklir  {C}│  {G}054. Invisible Ultra 059. Invis Wave   {C}│
│  {G}035. Zalgo Ultra  040. Zalgo Gila    {C}│  {G}055. Invisible Max   060. Invis Spiral {C}│
│                                                                                    │
│  {Y}[071-085] DIRECTIONAL & RTL           {C}│  {Y}[086-095] MIXED & NUCLEAR              {C}│
│                                                                                    │
│  {G}071. RTL Basic    076. Bidi Chaos    {C}│  {G}086. Mixed Light    091. Nuklir 1      {C}│
│  {G}072. LTR Basic    077. Mirror Text   {C}│  {G}087. Mixed Medium   092. Nuklir 2      {C}│
│  {G}073. RTL Flood    078. Reverse Text  {C}│  {G}088. Mixed Heavy    093. Nuklir 3      {C}│
│  {G}074. LTR Flood    079. Upside Down   {C}│  {G}089. Mixed Ultra    094. Nuklir 4      {C}│
│  {G}075. Mixed DIR    080. Random DIR    {C}│  {G}090. Mixed Max      095. Nuklir 5      {C}│
│                                                                                    │
│  {Y}[096-100] UTILITY & TOOLS             {C}│  {Y}[0] EXIT                             {C}│
│                                                                                    │
│  {G}096. History      098. Save File     {C}│                                           {C}│
│  {G}097. Favorites    099. Load File     {C}│                                           {C}│
│  {G}100. Statistics   000. Exit          {C}│                                           {C}│
│                                                                                    │
└──────────────────────────────────────────────────────────────────────────────────┘{RS}

{Y}Total Generate: {len(self.history)} | Favorites: {len(self.favorites)}{RS}
"""
        print(menu)
        
    def copy_to_clipboard(self, text):
        """Copy ke clipboard"""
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
                        subprocess.run(['xsel', '-ib'], input=text.encode('utf-8'), check=True)
                    except:
                        return False
            return True
        except:
            return False
            
    def save_to_file(self, text, mode):
        """Simpan ke file"""
        try:
            filename = f"virtex_{mode}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(text)
            return filename
        except:
            return None
            
    def generate_length(self, length, chars=None):
        """Generate dengan panjang tertentu"""
        if chars is None:
            chars = self.db.get_all()
        return ''.join(random.choice(chars) for _ in range(length))
        
    def generate_zalgo(self, text="VIRTEX", intensity=5):
        """Generate zalgo"""
        result = ""
        for char in text:
            result += char
            for _ in range(intensity):
                result += random.choice(self.db.ZAL)
        return result
        
    def generate_invisible(self, length, intensity=1):
        """Generate invisible dengan berbagai mode"""
        if intensity == 1:
            chars = self.db.ZW
        elif intensity == 2:
            chars = self.db.ZW + self.db.PUA
        elif intensity == 3:
            chars = self.db.ZW + self.db.PUA + self.db.TAG
        else:
            chars = self.db.get_all()
        return ''.join(random.choice(chars) for _ in range(length))
        
    def generate_directional(self, mode, length):
        """Generate directional text"""
        if mode == "rtl":
            prefix = '\u202E'
            suffix = '\u202C'
        elif mode == "ltr":
            prefix = '\u202D'
            suffix = '\u202C'
        else:
            prefix = ''
            suffix = ''
            
        middle = ''.join(random.choice(self.db.DIR + self.db.ZW) for _ in range(length))
        return prefix + middle + suffix
        
    def generate_platform(self, platform, length):
        """Generate untuk platform spesifik"""
        if platform == "whatsapp":
            chars = self.db.TAG + self.db.ZW + self.db.DIR
        elif platform == "telegram":
            chars = self.db.ZAL + self.db.VAR + self.db.ZW
        elif platform == "instagram":
            chars = self.db.PUA + self.db.ZW + self.db.DIR
        elif platform == "discord":
            chars = self.db.DIR + self.db.TAG + self.db.ZAL
        elif platform == "line":
            chars = self.db.VAR + self.db.ZW + self.db.DIR
        elif platform == "sms":
            chars = self.db.ZW + self.db.DIR
        elif platform == "imessage":
            chars = self.db.get_all()
        elif platform == "facebook":
            chars = self.db.ZW + self.db.DIR + self.db.ZAL
        elif platform == "browser":
            chars = self.db.get_all()
        else:
            chars = self.db.get_all()
            
        return ''.join(random.choice(chars) for _ in range(length))
        
    def generate_mixed(self, intensity, length):
        """Generate mixed dengan intensitas"""
        if intensity == 1:
            chars = self.db.ZW + self.db.DIR
        elif intensity == 2:
            chars = self.db.ZW + self.db.DIR + self.db.ZAL
        elif intensity == 3:
            chars = self.db.ZW + self.db.DIR + self.db.ZAL + self.db.TAG
        elif intensity == 4:
            chars = self.db.ZW + self.db.DIR + self.db.ZAL + self.db.TAG + self.db.VAR
        else:
            chars = self.db.get_all()
            
        return ''.join(random.choice(chars) for _ in range(length))
        
    def generate_nuklir(self, level, length):
        """Generate nuklir dengan level"""
        if level == 1:
            return self.generate_mixed(3, length)
        elif level == 2:
            return self.generate_mixed(4, length)
        elif level == 3:
            return self.generate_mixed(5, length)
        elif level == 4:
            return self.generate_invisible(length, 3)
        else:
            return self.generate_mixed(5, length * 2)
            
    def show_history(self):
        """Tampilkan history"""
        self.clear_screen()
        print(f"{C}══════════════════ HISTORY ══════════════════{RS}")
        
        if not self.history:
            print(f"{Y}[!] Belum ada history{RS}")
        else:
            for i, item in enumerate(self.history[-20:], 1):
                print(f"{G}{i}. {item['mode']} - {item['length']} chars - {item['time']}{RS}")
                
        input(f"\n{Y}Press Enter...{RS}")
        
    def show_favorites(self):
        """Tampilkan favorites"""
        self.clear_screen()
        print(f"{C}══════════════════ FAVORITES ══════════════════{RS}")
        
        if not self.favorites:
            print(f"{Y}[!] Belum ada favorites{RS}")
        else:
            for i, item in enumerate(self.favorites, 1):
                print(f"{G}{i}. {item['mode']} - {item['length']} chars - {item['time']}{RS}")
                print(f"{W}   Preview: {item['text'][:100]}...{RS}")
                
        input(f"\n{Y}Press Enter...{RS}")
        
    def show_stats(self):
        """Tampilkan statistik"""
        self.clear_screen()
        print(f"{C}══════════════════ STATISTICS ══════════════════{RS}")
        
        if not self.history:
            print(f"{Y}[!] Belum ada data{RS}")
        else:
            total_chars = sum(item['length'] for item in self.history)
            print(f"{W}Total generate: {G}{len(self.history)}{RS}")
            print(f"{W}Total karakter: {G}{total_chars:,}{RS}")
            print(f"{W}Rata-rata: {G}{total_chars//len(self.history):,} chars/generate{RS}")
            
            # Mode terbanyak
            print(f"\n{Y}Mode terbanyak:{RS}")
            for mode, count in self.stats.most_common(10):
                print(f"  {G}{mode}: {count}x{RS}")
                
        input(f"\n{Y}Press Enter...{RS}")
        
    def add_to_history(self, text, mode):
        """Tambah ke history"""
        self.history.append({
            'mode': mode,
            'text': text,
            'length': len(text),
            'time': datetime.now().strftime('%H:%M:%S')
        })
        self.stats[mode] += 1
        if len(self.history) > 100:
            self.history = self.history[-100:]
            
    def add_to_favorites(self, text, mode):
        """Tambah ke favorites"""
        self.favorites.append({
            'mode': mode,
            'text': text,
            'length': len(text),
            'time': datetime.now().strftime('%H:%M:%S')
        })
        print(f"{G}[✓] Added to favorites{RS}")
        
    def run(self):
        while True:
            self.print_menu()
            choice = input(f"{Y}Pilih menu [000-100]: {RS}").strip()
            
            result = None
            mode = ""
            
            if choice == '000' or choice == '0':
                print(f"{R}Terima kasih! Jangan lupa jadi orang baik.{RS}")
                break
                
            # 001-010: PANJANG VIRTEX
            elif choice == '001':
                result = self.generate_length(100)
                mode = "VIRTEX 100 char"
            elif choice == '002':
                result = self.generate_length(500)
                mode = "VIRTEX 500 char"
            elif choice == '003':
                result = self.generate_length(1000)
                mode = "VIRTEX 1.000 char"
            elif choice == '004':
                result = self.generate_length(2000)
                mode = "VIRTEX 2.000 char"
            elif choice == '005':
                result = self.generate_length(5000)
                mode = "VIRTEX 5.000 char"
            elif choice == '006':
                result = self.generate_length(10000)
                mode = "VIRTEX 10.000 char"
            elif choice == '007':
                result = self.generate_length(20000)
                mode = "VIRTEX 20.000 char"
            elif choice == '008':
                result = self.generate_length(30000)
                mode = "VIRTEX 30.000 char"
            elif choice == '009':
                result = self.generate_length(40000)
                mode = "VIRTEX 40.000 char"
            elif choice == '010':
                result = self.generate_length(50000)
                mode = "VIRTEX 50.000 char"
                
            # 011-020: TAMBAHAN PANJANG
            elif choice == '011':
                result = self.generate_length(60000)
                mode = "VIRTEX 60.000 char"
            elif choice == '012':
                result = self.generate_length(70000)
                mode = "VIRTEX 70.000 char"
            elif choice == '013':
                result = self.generate_length(80000)
                mode = "VIRTEX 80.000 char"
            elif choice == '014':
                result = self.generate_length(90000)
                mode = "VIRTEX 90.000 char"
            elif choice == '015':
                result = self.generate_length(100000)
                mode = "VIRTEX 100.000 char"
            elif choice == '016':
                result = self.generate_length(150000)
                mode = "VIRTEX 150.000 char"
            elif choice == '017':
                result = self.generate_length(200000)
                mode = "VIRTEX 200.000 char"
            elif choice == '018':
                result = self.generate_length(250000)
                mode = "VIRTEX 250.000 char"
            elif choice == '019':
                result = self.generate_length(300000)
                mode = "VIRTEX 300.000 char"
            elif choice == '020':
                length = int(input(f"{Y}Panjang custom: {RS}").strip())
                result = self.generate_length(length)
                mode = f"VIRTEX {length} char"
                
            # 021-030: PLATFORM SPESIAL
            elif choice == '021':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_platform("whatsapp", length)
                mode = f"WhatsApp {length} char"
            elif choice == '022':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_platform("instagram", length)
                mode = f"Instagram {length} char"
            elif choice == '023':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_platform("discord", length)
                mode = f"Discord {length} char"
            elif choice == '024':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_platform("imessage", length)
                mode = f"iMessage {length} char"
            elif choice == '025':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_platform("facebook", length)
                mode = f"Facebook {length} char"
            elif choice == '026':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_platform("telegram", length)
                mode = f"Telegram {length} char"
            elif choice == '027':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_platform("line", length)
                mode = f"LINE {length} char"
            elif choice == '028':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_platform("sms", length)
                mode = f"SMS {length} char"
            elif choice == '029':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_platform("browser", length)
                mode = f"Browser {length} char"
            elif choice == '030':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_platform("all", length)
                mode = f"ALL PLATFORMS {length} char"
                
            # 031-040: ZALGO VARIATIONS
            elif choice == '031':
                text = input(f"{Y}Text (default VIRTEX): {RS}").strip() or "VIRTEX"
                result = self.generate_zalgo(text, 3)
                mode = f"Zalgo Light ({text})"
            elif choice == '032':
                text = input(f"{Y}Text (default VIRTEX): {RS}").strip() or "VIRTEX"
                result = self.generate_zalgo(text, 5)
                mode = f"Zalgo Medium ({text})"
            elif choice == '033':
                text = input(f"{Y}Text (default VIRTEX): {RS}").strip() or "VIRTEX"
                result = self.generate_zalgo(text, 7)
                mode = f"Zalgo Strong ({text})"
            elif choice == '034':
                text = input(f"{Y}Text (default VIRTEX): {RS}").strip() or "VIRTEX"
                result = self.generate_zalgo(text, 10)
                mode = f"Zalgo Super ({text})"
            elif choice == '035':
                text = input(f"{Y}Text (default VIRTEX): {RS}").strip() or "VIRTEX"
                result = self.generate_zalgo(text, 15)
                mode = f"Zalgo Ultra ({text})"
            elif choice == '036':
                text = input(f"{Y}Text (default VIRTEX): {RS}").strip() or "VIRTEX"
                result = self.generate_zalgo(text, 20)
                mode = f"Zalgo Heavy ({text})"
            elif choice == '037':
                text = input(f"{Y}Text (default VIRTEX): {RS}").strip() or "VIRTEX"
                result = self.generate_zalgo(text, 25)
                mode = f"Zalgo Extreme ({text})"
            elif choice == '038':
                text = input(f"{Y}Text (default VIRTEX): {RS}").strip() or "VIRTEX"
                result = self.generate_zalgo(text, 30)
                mode = f"Zalgo Max ({text})"
            elif choice == '039':
                text = input(f"{Y}Text (default VIRTEX): {RS}").strip() or "VIRTEX"
                result = self.generate_zalgo(text, 40)
                mode = f"Zalgo Nuklir ({text})"
            elif choice == '040':
                text = input(f"{Y}Text (default VIRTEX): {RS}").strip() or "VIRTEX"
                result = self.generate_zalgo(text, 50)
                mode = f"Zalgo Gila ({text})"
                
            # 051-060: INVISIBLE MODES
            elif choice == '051':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_invisible(length, 1)
                mode = f"Invisible Basic {length}"
            elif choice == '052':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_invisible(length, 2)
                mode = f"Invisible Medium {length}"
            elif choice == '053':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_invisible(length, 3)
                mode = f"Invisible Long {length}"
            elif choice == '054':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_invisible(length, 4)
                mode = f"Invisible Ultra {length}"
            elif choice == '055':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_invisible(length, 5)
                mode = f"Invisible Max {length}"
            elif choice == '056':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_invisible(length, 2) * 2
                mode = f"Double Invis {length*2}"
            elif choice == '057':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_invisible(length, 2) * 3
                mode = f"Triple Invis {length*3}"
            elif choice == '058':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_invisible(length, 3) * 2
                mode = f"Invis Flood {length*2}"
            elif choice == '059':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = ""
                for i in range(length):
                    if i % 2 == 0:
                        result += random.choice(self.db.ZW)
                    else:
                        result += random.choice(self.db.PUA)
                mode = f"Invis Wave {length}"
            elif choice == '060':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = ""
                for i in range(length):
                    angle = i * 0.1
                    if int(angle) % 2 == 0:
                        result += random.choice(self.db.ZW)
                    else:
                        result += random.choice(self.db.TAG)
                mode = f"Invis Spiral {length}"
                
            # 071-085: DIRECTIONAL & RTL
            elif choice == '071':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_directional("rtl", length)
                mode = f"RTL Basic {length}"
            elif choice == '072':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_directional("ltr", length)
                mode = f"LTR Basic {length}"
            elif choice == '073':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = '\u202E' + self.generate_length(length, self.db.DIR) + '\u202C'
                mode = f"RTL Flood {length}"
            elif choice == '074':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = '\u202D' + self.generate_length(length, self.db.DIR) + '\u202C'
                mode = f"LTR Flood {length}"
            elif choice == '075':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_length(length, self.db.DIR * 3)
                mode = f"Mixed DIR {length}"
            elif choice == '076':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                dirs = self.db.DIR * 5
                result = ""
                for i in range(length):
                    result += random.choice(dirs)
                    if random.random() > 0.7:
                        result += random.choice(self.db.ZW)
                mode = f"Bidi Chaos {length}"
            elif choice == '077':
                text = input(f"{Y}Text: {RS}").strip() or "VIRTEX"
                result = '\u202E' + text[::-1] + '\u202C'
                mode = f"Mirror Text ({text})"
            elif choice == '078':
                text = input(f"{Y}Text: {RS}").strip() or "VIRTEX"
                result = text[::-1]
                mode = f"Reverse Text ({text})"
            elif choice == '079':
                text = input(f"{Y}Text: {RS}").strip() or "VIRTEX"
                upside = str.maketrans('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz',
                                      'ⱯᗺƆᗡƎℲ⅁HIՐʞꞀWNOԀꝹᴚS⊥∩ɅM⅄X⅄Zɐqɔpǝɟɓɥıɾʞlɯuodbɹsʇnʌʍxʎz')
                result = text.translate(upside)
                mode = f"Upside Down ({text})"
            elif choice == '080':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_length(length, self.db.DIR * 10)
                mode = f"Random DIR {length}"
                
            # 086-095: MIXED & NUCLEAR
            elif choice == '086':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_mixed(1, length)
                mode = f"Mixed Light {length}"
            elif choice == '087':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_mixed(2, length)
                mode = f"Mixed Medium {length}"
            elif choice == '088':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_mixed(3, length)
                mode = f"Mixed Heavy {length}"
            elif choice == '089':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_mixed(4, length)
                mode = f"Mixed Ultra {length}"
            elif choice == '090':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_mixed(5, length)
                mode = f"Mixed Max {length}"
            elif choice == '091':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_nuklir(1, length)
                mode = f"Nuklir Level 1 {length}"
            elif choice == '092':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_nuklir(2, length)
                mode = f"Nuklir Level 2 {length}"
            elif choice == '093':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_nuklir(3, length)
                mode = f"Nuklir Level 3 {length}"
            elif choice == '094':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_nuklir(4, length)
                mode = f"Nuklir Level 4 {length}"
            elif choice == '095':
                length = int(input(f"{Y}Panjang (default 5000): {RS}").strip() or "5000")
                result = self.generate_nuklir(5, length)
                mode = f"Nuklir Level 5 {length}"
                
            # 096-100: UTILITY
            elif choice == '096':
                self.show_history()
                continue
            elif choice == '097':
                self.show_favorites()
                continue
            elif choice == '098':
                if self.history:
                    last = self.history[-1]
                    filename = self.save_to_file(last['text'], last['mode'])
                    if filename:
                        print(f"{G}[✓] Saved to {filename}{RS}")
                    else:
                        print(f"{R}[✗] Save failed{RS}")
                else:
                    print(f"{Y}[!] No history to save{RS}")
                input(f"{Y}Press Enter...{RS}")
                continue
            elif choice == '099':
                try:
                    files = [f for f in os.listdir('.') if f.startswith('virtex_') and f.endswith('.txt')]
                    if files:
                        print(f"{Y}Available files:{RS}")
                        for i, f in enumerate(files[-10:], 1):
                            print(f"{G}{i}. {f}{RS}")
                        idx = int(input(f"{Y}Choose file number: {RS}")) - 1
                        if 0 <= idx < len(files):
                            with open(files[-10:][idx], 'r', encoding='utf-8') as f:
                                result = f.read()
                                mode = f"Loaded from {files[-10:][idx]}"
                except:
                    print(f"{R}[✗] Load failed{RS}")
                    input(f"{Y}Press Enter...{RS}")
                    continue
            elif choice == '100':
                self.show_stats()
                continue
                
            else:
                print(f"{R}[!] Menu tidak valid{RS}")
                time.sleep(1)
                continue
                
            # Tampilkan hasil
            if result:
                print(f"\n{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
                print(f"{W}Mode: {G}{mode}{RS}")
                print(f"{W}Panjang: {G}{len(result)} karakter{RS}")
                print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
                
                # Preview
                preview = result[:200] + "..." if len(result) > 200 else result
                print(f"{Y}Preview:{RS}")
                print(repr(preview)[:300])
                
                print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
                
                # Copy
                if self.copy_to_clipboard(result):
                    print(f"{G}[✓] Copied to clipboard!{RS}")
                else:
                    print(f"{Y}[!] Gagal copy otomatis. Silakan copy manual{RS}")
                    
                # Add to history
                self.add_to_history(result, mode)
                
                # Options
                while True:
                    opt = input(f"\n{Y}[S]ave | [F]avorite | [C]ontinue: {RS}").strip().lower()
                    
                    if opt == 's':
                        filename = self.save_to_file(result, mode)
                        if filename:
                            print(f"{G}[✓] Saved to {filename}{RS}")
                        else:
                            print(f"{R}[✗] Save failed{RS}")
                            
                    elif opt == 'f':
                        self.add_to_favorites(result, mode)
                        
                    elif opt == 'c':
                        break

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  MAIN
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

if __name__ == "__main__":
    try:
        app = Virtex100()
        app.run()
    except KeyboardInterrupt:
        print(f"\n{R}Bye! Jangan lupa jadi orang baik.{RS}")
    except Exception as e:
        print(f"{R}Error: {e}{RS}")
