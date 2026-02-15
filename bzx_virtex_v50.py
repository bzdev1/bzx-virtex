#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# BZX VIRTEX v5.0 - 50+ FITUR NUCLEAR
# TEMBUS SEMUA OS | FOR EDUCATIONAL PURPOSES ONLY
# https://github.com/bzdev1/bzx-virtex

import os
import sys
import random
import time
import json
import base64
import hashlib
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
#  BANNER NUCLEAR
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
║{C}                    BZX VIRTEX v5.0 - 50+ FITUR NUCLEAR                         {R}║
║{Y}            FOR EDUCATIONAL PURPOSES ONLY - BZX EDITION                        {R}║
║{W}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{R}║
║                                                                                  ║
║{M}          📱 Android | 🍏 iOS | 💻 Windows | 🐧 Linux | 🍎 Mac | 🌐 Web        {R}║
║{M}      🔥 50+ FITUR | AUTO COPY | SAVE FILE | ENKRIPSI | DEKRIPSI 🔥          {R}║
║{M}          💀 TEMBUS SEMUA APLIKASI | NO ROOT | 100% WORK 💀                  {R}║
║                                                                                  ║
╚══════════════════════════════════════════════════════════════════════════════╝
{RS}"""

DISCLAIMER = f"""
{R}╔══════════════════════════════════════════════════════════════════════════════╗
║                         ⚠️  DISCLAIMER NUKLIR  ⚠️                              ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  {Y}[!] TOOL INI HANYA UNTUK TUJUAN PENDIDIKAN{RS}{R}                                   ║
║  {Y}[!] DILARANG DIGUNAKAN UNTUK SPAM ATAU BULLY{RS}{R}                                ║
║  {Y}[!] WHATSAPP/TELEGRAM/IG BISA BANNED AKUN{RS}{R}                                   ║
║  {Y}[!] BISA BIKIN ORANG KESEL & BLOKIR LU{RS}{R}                                      ║
║  {Y}[!] BISA BIKIN GRUP CHAT CRASH/LAG{RS}{R}                                          ║
║  {Y}[!] DEVELOPER TIDAK BERTANGGUNG JAWAB{RS}{R}                                       ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  {G}✓ Gunakan dengan bijak, atau siap-siap di-unfollow semua temen{RS}{R}             ║
║  {G}✓ Jangan jadi orang menyebalkan{RS}{R}                                             ║
║  {G}✓ Ingat karma itu ada{RS}{R}                                                       ║
╚══════════════════════════════════════════════════════════════════════════════╝
{RS}"""

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  UNICODE NUCLEAR DATABASE
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

class UnicodeNuclear:
    """Database karakter Unicode untuk virtex"""
    
    # Zero-width characters (invisible)
    ZERO_WIDTH = [
        '\u200B', '\u200C', '\u200D', '\u200E', '\u200F',  # Zero-width
        '\uFEFF', '\u2060', '\u2061', '\u2062', '\u2063',  # Invisible
        '\u2064', '\u206A', '\u206B', '\u206C', '\u206D',  # More invis
        '\u206E', '\u206F', '\uFFF9', '\uFFFA', '\uFFFB',  # Invis
        '\u00AD', '\u034F', '\u061C', '\u06D4', '\u070F',  # Soft hyphen etc
        '\u115F', '\u1160', '\u180B', '\u180C', '\u180D',  # Hangul filler
        '\u2000', '\u2001', '\u2002', '\u2003', '\u2004',  # Spaces
        '\u2005', '\u2006', '\u2007', '\u2008', '\u2009',  # Spaces
        '\u200A', '\u200B', '\u2028', '\u2029', '\u202A',  # Line sep
        '\u202B', '\u202C', '\u202D', '\u202E', '\u202F',  # Directional
        '\u205F', '\u2065', '\u3000', '\u3164', '\uFFA0',  # More spaces
    ]
    
    # Zalgo combining characters
    ZALGO = [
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
        '\u0350', '\u0351', '\u0352', '\u0353', '\u0354',
        '\u0355', '\u0356', '\u0357', '\u0358', '\u0359',
        '\u035A', '\u035B', '\u035C', '\u035D', '\u035E',
        '\u035F', '\u0360', '\u0361', '\u0362', '\u0363',
        '\u0364', '\u0365', '\u0366', '\u0367', '\u0368',
        '\u0369', '\u036A', '\u036B', '\u036C', '\u036D',
        '\u036E', '\u036F',
    ]
    
    # Directional override
    DIRECTIONAL = [
        '\u202A', '\u202B', '\u202C', '\u202D', '\u202E',  # LRE, RLE, PDF, LRO, RLO
        '\u2066', '\u2067', '\u2068', '\u2069',            # LRI, RLI, FSI, PDI
        '\u200E', '\u200F',                                # LRM, RLM
        '\u061C',                                          # ALM
    ]
    
    # Arabic/Persian/Urdu
    ARABIC = [
        '؀', '؁', '؂', '؃', '؄', '؅', '؆', '؇', '؈', '؉', '؊',
        '؋', '،', '؍', '؎', '؏', 'ؐ', 'ؑ', 'ؒ', 'ؓ', 'ؔ', 'ؕ',
        'ؖ', 'ؗ', 'ؘ', 'ؙ', 'ؚ', '؛', '؜', '؝', '؞', '؟',
        'ؠ', 'ء', 'آ', 'أ', 'ؤ', 'إ', 'ئ', 'ا', 'ب', 'ة', 'ت',
        'ث', 'ج', 'ح', 'خ', 'د', 'ذ', 'ر', 'ز', 'س', 'ش', 'ص',
        'ض', 'ط', 'ظ', 'ع', 'غ', 'ػ', 'ؼ', 'ؽ', 'ؾ', 'ؿ',
        'ـ', 'ف', 'ق', 'ك', 'ل', 'م', 'ن', 'ه', 'و', 'ى', 'ي',
        'پ', 'چ', 'ژ', 'ک', 'گ', 'ں', 'ھ', 'ہ', 'ۂ', 'ۃ', 'ۆ',
        'ۇ', 'ۈ', 'ۉ', 'ۊ', 'ۋ', 'ی', 'ۍ', 'ێ', 'ې', 'ۑ',
    ]
    
    # Special characters
    SPECIAL = [
        '‮', '‭', '‮', '⁦', '⁧', '⁨', '⁩', '⸮',  # Reverse, mirror
        'ㅤ', 'ᅠ', '᠎', '　', '﻿', '҉', '҈', '҉',  # Invisible hangul
        ' ', 'ᚁ', 'ᚂ', 'ᚃ', 'ᚄ', 'ᚅ', 'ᚆ', 'ᚇ',  # Ogham
        '𐀀', '𐀁', '𐀂', '𐀃', '𐀄', '𐀅', '𐀆', '𐀇',  # Linear B
        '𐎀', '𐎁', '𐎂', '𐎃', '𐎄', '𐎅', '𐎆', '𐎇',  # Ugaritic
        '𐒀', '𐒁', '𐒂', '𐒃', '𐒄', '𐒅', '𐒆', '𐒇',  # Osmanya
        '𐠀', '𐠁', '𐠂', '𐠃', '𐠄', '𐠅', '𐠆', '𐠇',  # Cypriot
        '𐤀', '𐤁', '𐤂', '𐤃', '𐤄', '𐤅', '𐤆', '𐤇',  # Phoenician
        '𐦀', '𐦁', '𐦂', '𐦃', '𐦄', '𐦅', '𐦆', '𐦇',  # Meroitic
    ]
    
    # Emoji combinations
    EMOJI_COMBOS = [
        '👨‍👩‍👧‍👦', '👨‍👩‍👦‍👦', '👨‍👩‍👧‍👧', '👨‍👨‍👧‍👦',
        '👩‍👩‍👧‍👦', '👨‍👧‍👦', '👩‍👧‍👦', '👨‍👦‍👦',
        '👩‍👦‍👦', '👨‍👧‍👧', '👩‍👧‍👧', '👨‍👨‍👦',
        '👨‍👨‍👧', '👩‍👩‍👦', '👩‍👩‍👧', '👨‍👩‍👦',
        '👨‍👩‍👧', '👨‍👩‍👧‍👦', '👨‍👩‍👦‍👦', '👨‍👩‍👧‍👧',
        '🏳️‍🌈', '🏳️‍⚧️', '🏴‍☠️', '🇮🇩', '🇺🇸', '🇯🇵', '🇰🇷',
        '👁️‍🗨️', '👤‍👥', '🗣️‍👥', '🧑‍🤝‍🧑', '👫', '👬', '👭',
        '🧔‍♂️', '🧔‍♀️', '👨‍🦰', '👩‍🦰', '👨‍🦱', '👩‍🦱',
    ]
    
    # Mathematical symbols
    MATH = [
        '∫', '∬', '∭', '∮', '∯', '∰', '∱', '∲', '∳',
        '∑', '∏', '∐', '∔', '∓', '∖', '∗', '∘', '∙',
        '√', '∛', '∜', '∝', '∞', '∟', '∠', '∡', '∢',
        '∣', '∤', '∥', '∦', '∧', '∨', '∩', '∪', '∫',
        '∬', '∭', '∮', '∯', '∰', '∱', '∲', '∳', '∴',
        '∵', '∶', '∷', '∸', '∹', '∺', '∻', '∼', '∽',
        '∾', '∿', '≀', '≁', '≂', '≃', '≄', '≅', '≆',
        '≇', '≈', '≉', '≊', '≋', '≌', '≍', '≎', '≏',
    ]
    
    # Box drawing
    BOX = [
        '─', '━', '│', '┃', '┌', '┐', '└', '┘', '├',
        '┤', '┬', '┴', '┼', '┠', '┨', '┷', '┯', '┰',
        '╌', '╍', '╎', '╏', '═', '║', '╒', '╓', '╔',
        '╕', '╖', '╗', '╘', '╙', '╚', '╛', '╜', '╝',
        '╞', '╟', '╠', '╡', '╢', '╣', '╤', '╥', '╦',
        '╧', '╨', '╩', '╪', '╫', '╬', '╭', '╮', '╯',
        '╰', '╱', '╲', '╳', '╴', '╵', '╶', '╷', '╸',
    ]
    
    # Block elements
    BLOCKS = [
        '█', '▉', '▊', '▋', '▌', '▍', '▎', '▏', '▐',
        '░', '▒', '▓', '▔', '▕', '▖', '▗', '▘', '▙',
        '▚', '▛', '▜', '▝', '▞', '▟', '■', '□', '▢',
        '▣', '▤', '▥', '▦', '▧', '▨', '▩', '▪', '▫',
    ]
    
    # Braille patterns
    BRAILLE = [
        '⠀', '⠁', '⠂', '⠃', '⠄', '⠅', '⠆', '⠇',
        '⠈', '⠉', '⠊', '⠋', '⠌', '⠍', '⠎', '⠏',
        '⠐', '⠑', '⠒', '⠓', '⠔', '⠕', '⠖', '⠗',
        '⠘', '⠙', '⠚', '⠛', '⠜', '⠝', '⠞', '⠟',
        '⠠', '⠡', '⠢', '⠣', '⠤', '⠥', '⠦', '⠧',
        '⠨', '⠩', '⠪', '⠫', '⠬', '⠭', '⠮', '⠯',
    ]
    
    # Runes
    RUNES = [
        'ᚠ', 'ᚡ', 'ᚢ', 'ᚣ', 'ᚤ', 'ᚥ', 'ᚦ', 'ᚧ',
        'ᚨ', 'ᚩ', 'ᚪ', 'ᚫ', 'ᚬ', 'ᚭ', 'ᚮ', 'ᚯ',
        'ᚰ', 'ᚱ', 'ᚲ', 'ᚳ', 'ᚴ', 'ᚵ', 'ᚶ', 'ᚷ',
        'ᚸ', 'ᚹ', 'ᚺ', 'ᚻ', 'ᚼ', 'ᚽ', 'ᚾ', 'ᚿ',
        'ᛀ', 'ᛁ', 'ᛂ', 'ᛃ', 'ᛄ', 'ᛅ', 'ᛆ', 'ᛇ',
    ]
    
    # Cuneiform
    CUNEIFORM = [
        '𒀀', '𒀁', '𒀂', '𒀃', '𒀄', '𒀅', '𒀆', '𒀇',
        '𒀈', '𒀉', '𒀊', '𒀋', '𒀌', '𒀍', '𒀎', '𒀏',
        '𒀐', '𒀑', '𒀒', '𒀓', '𒀔', '𒀕', '𒀖', '𒀗',
        '𒀘', '𒀙', '𒀚', '𒀛', '𒀜', '𒀝', '𒀞', '𒀟',
    ]
    
    # Egyptian hieroglyphs
    HIEROGLYPHS = [
        '𓀀', '𓀁', '𓀂', '𓀃', '𓀄', '𓀅', '𓀆', '𓀇',
        '𓀈', '𓀉', '𓀊', '𓀋', '𓀌', '𓀍', '𓀎', '𓀏',
        '𓀐', '𓀑', '𓀒', '𓀓', '𓀔', '𓀕', '𓀖', '𓀗',
        '𓀘', '𓀙', '𓀚', '𓀛', '𓀜', '𓀝', '𓀞', '𓀟',
    ]
    
    # Musical symbols
    MUSIC = [
        '♪', '♫', '♩', '♬', '♭', '♮', '♯', '𝄞', '𝄟',
        '𝄠', '𝄡', '𝄢', '𝄣', '𝄤', '𝄥', '𝄦', '𝄩', '𝄪',
        '𝄫', '𝄬', '𝄭', '𝄮', '𝄯', '𝄰', '𝄱', '𝄲', '𝄳',
    ]
    
    # Currency symbols
    CURRENCY = [
        '$', '€', '£', '¥', '¢', '₿', '₹', '₩', '₪',
        '₫', '₭', '₮', '₯', '₰', '₱', '₲', '₳', '₴',
        '₵', '₶', '₷', '₸', '₹', '₺', '₻', '₼', '₽',
    ]
    
    # Arrows
    ARROWS = [
        '←', '↑', '→', '↓', '↔', '↕', '↖', '↗', '↘',
        '↙', '↚', '↛', '↜', '↝', '↞', '↟', '↠', '↡',
        '↢', '↣', '↤', '↥', '↦', '↧', '↨', '↩', '↪',
        '↫', '↬', '↭', '↮', '↯', '↰', '↱', '↲', '↳',
    ]
    
    # Dingbats
    DINGBATS = [
        '✀', '✁', '✂', '✃', '✄', '✅', '✆', '✇', '✈',
        '✉', '✊', '✋', '✌', '✍', '✎', '✏', '✐', '✑',
        '✒', '✓', '✔', '✕', '✖', '✗', '✘', '✙', '✚',
        '✛', '✜', '✝', '✞', '✟', '✠', '✡', '✢', '✣',
    ]
    
    # Zodiac
    ZODIAC = [
        '♈', '♉', '♊', '♋', '♌', '♍', '♎', '♏',
        '♐', '♑', '♒', '♓', '⛎', '♂', '♀', '⚥',
    ]
    
    # Planets
    PLANETS = [
        '☿', '♀', '🌍', '♂', '♃', '♄', '♅', '♆', '♇',
    ]
    
    # Weather
    WEATHER = [
        '☀', '☁', '☂', '☃', '☄', '★', '☆', '☇', '☈',
        '☉', '☊', '☋', '☌', '☍', '☎', '☏', '☐', '☑',
    ]
    
    # Astrological
    ASTRO = [
        '☼', '☽', '☾', '☿', '♀', '♁', '♂', '♃', '♄',
        '♅', '♆', '♇', '♈', '♉', '♊', '♋', '♌', '♍',
    ]
    
    @classmethod
    def get_all(cls):
        """Get all characters combined"""
        all_chars = []
        for attr in dir(cls):
            if not attr.startswith('_') and attr.isupper():
                chars = getattr(cls, attr)
                if isinstance(chars, list):
                    all_chars.extend(chars)
        return all_chars
    
    @classmethod
    def get_categories(cls):
        """Get all category names"""
        return [attr for attr in dir(cls) if not attr.startswith('_') and attr.isupper()]

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  VIRTEX GENERATOR NUCLEAR
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

class VirtexNuclear:
    def __init__(self):
        self.unicode = UnicodeNuclear()
        self.history = []
        self.favorites = []
        self.stats = Counter()
        self.config = {
            'auto_copy': True,
            'save_history': True,
            'max_history': 100,
            'theme': 'dark',
            'language': 'id'
        }
        
    def clear_screen(self):
        os.system('clear' if os.name == 'posix' else 'cls')
        
    def print_header(self, title):
        print(f"\n{C}══════════════════════════════════════════════════════════{RS}")
        print(f"{W}                    {title}                         {RS}")
        print(f"{C}══════════════════════════════════════════════════════════{RS}")
        
    def print_menu(self):
        self.clear_screen()
        print(BANNER)
        print(DISCLAIMER)
        
        menu = f"""
{C}┌─────────────────────────────────────────────────────────────────────────────┐
│{W}                      BZX VIRTEX v5.0 - NUCLEAR MENU                           {C}│
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                               │
│  {G}[001-010] INVISIBLE & ZALGO           {C}│  {G}[011-020] DIRECTIONAL & RTL          {C}│
│  {G}001. Zero-Width (Invisible)           {C}│  {G}011. RTL Override Basic             {C}│
│  {G}002. Double Invisible                 {C}│  {G}012. LTR Override                   {C}│
│  {G}003. Triple Invisible                 {C}│  {G}013. Mixed Directional              {C}│
│  {G}004. Zalgo Light (Intensity 3)        {C}│  {G}014. Bidi Chaos                     {C}│
│  {G}005. Zalgo Medium (Intensity 5)       {C}│  {G}015. RTL + Invisible                {C}│
│  {G}006. Zalgo Heavy (Intensity 10)       {C}│  {G}016. LTR + Zalgo                    {C}│
│  {G}007. Zalgo Extreme (Intensity 20)     {C}│  {G}017. Directional Flood              {C}│
│  {G}008. Invisible + Zalgo                {C}│  {G}018. Mirror Text                    {C}│
│  {G}009. Invisible Flood                  {C}│  {G}019. Reverse Text                   {C}│
│  {G}010. Zalgo Word Wrap                  {C}│  {G}020. Upside Down                    {C}│
├─────────────────────────────────────────────────────────────────────────────┤
│  {G}[021-030] ARABIC & SPECIAL            {C}│  {G}[031-040] EMOJI & SYMBOLS            {C}│
│  {G}021. Arabic Mix                       {C}│  {G}031. Emoji Combos                   {C}│
│  {G}022. Persian/Urdu                     {C}│  {G}032. Emoji Flood                    {C}│
│  {G}023. Arabic + Invisible               {C}│  {G}033. Math Symbols                   {C}│
│  {G}024. Arabic + Zalgo                    {C}│  {G}034. Box Drawing                    {C}│
│  {G}025. Special Characters                {C}│  {G}035. Block Elements                 {C}│
│  {G}026. Ogham Runes                       {C}│  {G}036. Braille                        {C}│
│  {G}027. Linear B                          {C}│  {G}037. Runes                          {C}│
│  {G}028. Ugaritic                          {C}│  {G}038. Cuneiform                      {C}│
│  {G}029. Phoenician                        {C}│  {G}039. Hieroglyphs                    {C}│
│  {G}030. Osmanya                           {C}│  {G}040. Musical Symbols                {C}│
├─────────────────────────────────────────────────────────────────────────────┤
│  {G}[041-050] ADVANCED & MIXED            {C}│  {G}[051-060] UTILITY & TOOLS            {C}│
│  {G}041. Mixed Mode Light                  {C}│  {G}051. Custom Text Virtex             {C}│
│  {G}042. Mixed Mode Medium                 {C}│  {G}052. Length Generator               {C}│
│  {G}043. Mixed Mode Heavy                  {C}│  {G}053. Crash Test                     {C}│
│  {G}044. Nuclear Mode (All)                {C}│  {G}054. Unicode Stress                 {C}│
│  {G}045. Super Virtex MAX                  {C}│  {G}055. Save to File                   {C}│
│  {G}046. Infinite Loop                     {C}│  {G}056. Load from File                 {C}│
│  {G}047. Random Generator                  {C}│  {G}057. Enkripsi Text                  {C}│
│  {G}048. Pattern Generator                 {C}│  {G}058. Dekripsi Text                  {C}│
│  {G}049. Wave Pattern                       {C}│  {G}059. History Viewer                 {C}│
│  {G}050. Spiral Pattern                     {C}│  {G}060. Favorites Manager              {C}│
├─────────────────────────────────────────────────────────────────────────────┤
│  {G}[061-070] DECORATIVE                   {C}│  {G}[071-080] WEIRD & FUN                {C}│
│  {G}061. Currency Symbols                   {C}│  {G}071. Zodiac Signs                   {C}│
│  {G}062. Arrows                            {C}│  {G}072. Planets                        {C}│
│  {G}063. Dingbats                          {C}│  {G}073. Weather                        {C}│
│  {G}064. Geometric Shapes                  {C}│  {G}074. Astrological                   {C}│
│  {G}065. Technical Symbols                 {C}│  {G}075. Playing Cards                  {C}│
│  {G}066. Letterlike Symbols                {C}│  {G}076. Chess Symbols                  {C}│
│  {G}067. Number Forms                      {C}│  {G}077. Game Symbols                   {C}│
│  {G}068. Enclosed Alphanumeric             {C}│  {G}078. Transport Symbols              {C}│
│  {G}069. Enclosed CJK                      {C}│  {G}079. Map Symbols                    {C}│
│  {G}070. Ideographic                       {C}│  {G}080. Alchemical Symbols             {C}│
├─────────────────────────────────────────────────────────────────────────────┤
│  {R}[999] EXIT                              {C}│  {Y}[888] ABOUT & STATS                  {C}│
└─────────────────────────────────────────────────────────────────────────────┘{RS}

{Y}Total Fitur: 80+ | History: {len(self.history)} | Favorites: {len(self.favorites)}{RS}
"""
        print(menu)
        
    def copy_to_clipboard(self, text):
        """Copy to clipboard cross-platform"""
        try:
            if sys.platform == 'win32':
                import subprocess
                subprocess.run(['clip'], input=text.strip().encode('utf-16'), check=True)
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
            
    def save_to_file(self, text, mode_name):
        """Save text to file"""
        try:
            filename = f"virtex_{mode_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(text)
            return filename
        except:
            return None
            
    def load_from_file(self):
        """Load text from file"""
        try:
            files = [f for f in os.listdir('.') if f.startswith('virtex_') and f.endswith('.txt')]
            if not files:
                return None
                
            print(f"\n{Y}Available files:{RS}")
            for i, f in enumerate(files[-10:], 1):
                print(f"{G}{i}. {f}{RS}")
                
            choice = input(f"\n{Y}Choose file number (or 0 to cancel): {RS}").strip()
            if choice == '0':
                return None
                
            try:
                idx = int(choice) - 1
                if 0 <= idx < len(files):
                    with open(files[-10:][idx], 'r', encoding='utf-8') as f:
                        return f.read()
            except:
                pass
        except:
            pass
        return None
        
    def encrypt_text(self, text):
        """Simple encryption for fun"""
        try:
            key = hashlib.md5(str(datetime.now()).encode()).hexdigest()[:8]
            encoded = base64.b64encode(text.encode()).decode()
            return f"[ENCRYPTED with {key}]\n{encoded}"
        except:
            return text
            
    def decrypt_text(self, text):
        """Simple decryption"""
        try:
            if text.startswith('[ENCRYPTED'):
                parts = text.split('\n', 1)
                if len(parts) > 1:
                    decoded = base64.b64decode(parts[1].encode()).decode()
                    return decoded
            return text
        except:
            return text
            
    def add_to_history(self, text, mode):
        """Add result to history"""
        self.history.append({
            'mode': mode,
            'text': text,
            'time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'length': len(text)
        })
        self.stats[mode] += 1
        if len(self.history) > self.config['max_history']:
            self.history = self.history[-self.config['max_history']:]
            
    def show_history(self):
        """Show generation history"""
        self.print_header("HISTORY VIEWER")
        
        if not self.history:
            print(f"{Y}[!] Belum ada history{RS}")
        else:
            for i, item in enumerate(self.history[-20:], 1):
                print(f"{G}{i}. {item['time']} - {item['mode']} ({item['length']} chars){RS}")
                
        input(f"\n{Y}Press Enter...{RS}")
        
    def show_stats(self):
        """Show statistics"""
        self.print_header("STATISTICS")
        
        print(f"{W}Total generations: {G}{len(self.history)}{RS}")
        print(f"{W}Total favorites: {G}{len(self.favorites)}{RS}")
        print(f"{W}Most used modes:{RS}")
        
        for mode, count in self.stats.most_common(10):
            print(f"  {G}{mode}: {count}x{RS}")
            
        input(f"\n{Y}Press Enter...{RS}")
        
    def show_favorites(self):
        """Show favorites"""
        self.print_header("FAVORITES")
        
        if not self.favorites:
            print(f"{Y}[!] Belum ada favorites{RS}")
        else:
            for i, item in enumerate(self.favorites, 1):
                print(f"{G}{i}. {item['mode']} - {item['time']}{RS}")
                print(f"{W}   Preview: {item['text'][:50]}...{RS}")
                
        input(f"\n{Y}Press Enter...{RS}")
        
    def add_to_favorites(self, text, mode):
        """Add to favorites"""
        self.favorites.append({
            'mode': mode,
            'text': text,
            'time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        })
        print(f"{G}[✓] Added to favorites{RS}")
        
    def generate(self, mode, **kwargs):
        """Generate virtex based on mode"""
        result = ""
        mode_name = ""
        
        # 001-010: INVISIBLE & ZALGO
        if mode == '001':
            length = kwargs.get('length', 200)
            result = ''.join(random.choice(self.unicode.ZERO_WIDTH) for _ in range(length))
            mode_name = "Zero-Width Invisible"
            
        elif mode == '002':
            length = kwargs.get('length', 200)
            result = ''.join(random.choice(self.unicode.ZERO_WIDTH) for _ in range(length))
            result += ''.join(random.choice(self.unicode.ZERO_WIDTH) for _ in range(length))
            mode_name = "Double Invisible"
            
        elif mode == '003':
            length = kwargs.get('length', 200)
            result = ''.join(random.choice(self.unicode.ZERO_WIDTH) for _ in range(length))
            result += ''.join(random.choice(self.unicode.ZERO_WIDTH) for _ in range(length))
            result += ''.join(random.choice(self.unicode.ZERO_WIDTH) for _ in range(length))
            mode_name = "Triple Invisible"
            
        elif mode == '004':
            text = kwargs.get('text', "VIRTEX")
            intensity = kwargs.get('intensity', 3)
            result = ""
            for char in text:
                result += char
                for _ in range(intensity):
                    result += random.choice(self.unicode.ZALGO)
            mode_name = f"Zalgo Light ({intensity})"
            
        elif mode == '005':
            text = kwargs.get('text', "VIRTEX")
            intensity = kwargs.get('intensity', 5)
            result = ""
            for char in text:
                result += char
                for _ in range(intensity):
                    result += random.choice(self.unicode.ZALGO)
            mode_name = f"Zalgo Medium ({intensity})"
            
        elif mode == '006':
            text = kwargs.get('text', "VIRTEX")
            intensity = kwargs.get('intensity', 10)
            result = ""
            for char in text:
                result += char
                for _ in range(intensity):
                    result += random.choice(self.unicode.ZALGO)
            mode_name = f"Zalgo Heavy ({intensity})"
            
        elif mode == '007':
            text = kwargs.get('text', "VIRTEX")
            intensity = kwargs.get('intensity', 20)
            result = ""
            for char in text:
                result += char
                for _ in range(intensity):
                    result += random.choice(self.unicode.ZALGO)
            mode_name = f"Zalgo Extreme ({intensity})"
            
        elif mode == '008':
            text = kwargs.get('text', "VIRTEX")
            result = ""
            for char in text:
                result += char
                # Invisible
                result += random.choice(self.unicode.ZERO_WIDTH)
                # Zalgo
                for _ in range(3):
                    result += random.choice(self.unicode.ZALGO)
            mode_name = "Invisible + Zalgo"
            
        elif mode == '009':
            length = kwargs.get('length', 500)
            result = ""
            for _ in range(length):
                result += random.choice(self.unicode.ZERO_WIDTH)
                if random.random() > 0.7:
                    result += random.choice(self.unicode.ZALGO)
            mode_name = "Invisible Flood"
            
        elif mode == '010':
            text = kwargs.get('text', "VIRTEX VIRTEX VIRTEX")
            words = text.split()
            result = ""
            for word in words:
                for char in word:
                    result += char
                    for _ in range(3):
                        result += random.choice(self.unicode.ZALGO)
                result += " " * random.randint(1, 3)
                result += random.choice(self.unicode.ZERO_WIDTH)
            mode_name = "Zalgo Word Wrap"
            
        # 011-020: DIRECTIONAL & RTL
        elif mode == '011':
            text = kwargs.get('text', "VIRTEX")
            result = '\u202E' + text + '\u202C'
            mode_name = "RTL Override Basic"
            
        elif mode == '012':
            text = kwargs.get('text', "VIRTEX")
            result = '\u202D' + text + '\u202C'
            mode_name = "LTR Override"
            
        elif mode == '013':
            text = kwargs.get('text', "VIRTEX")
            result = ""
            for char in text:
                result += char
                result += random.choice(self.unicode.DIRECTIONAL)
            mode_name = "Mixed Directional"
            
        elif mode == '014':
            length = kwargs.get('length', 100)
            result = ""
            for _ in range(length):
                result += random.choice(self.unicode.DIRECTIONAL)
            mode_name = "Bidi Chaos"
            
        elif mode == '015':
            text = kwargs.get('text', "VIRTEX")
            result = '\u202E'
            for char in text:
                result += char
                result += random.choice(self.unicode.ZERO_WIDTH)
            result += '\u202C'
            mode_name = "RTL + Invisible"
            
        elif mode == '016':
            text = kwargs.get('text', "VIRTEX")
            result = '\u202D'
            for char in text:
                result += char
                for _ in range(3):
                    result += random.choice(self.unicode.ZALGO)
            result += '\u202C'
            mode_name = "LTR + Zalgo"
            
        elif mode == '017':
            length = kwargs.get('length', 200)
            result = ""
            for _ in range(length):
                result += random.choice(self.unicode.DIRECTIONAL)
                result += random.choice(self.unicode.ZERO_WIDTH)
                result += random.choice(self.unicode.ZALGO)
            mode_name = "Directional Flood"
            
        elif mode == '018':
            text = kwargs.get('text', "VIRTEX")
            result = text[::-1]
            result = '\u202E' + result + '\u202C'
            mode_name = "Mirror Text"
            
        elif mode == '019':
            text = kwargs.get('text', "VIRTEX")
            result = text[::-1]
            mode_name = "Reverse Text"
            
        elif mode == '020':
            text = kwargs.get('text', "VIRTEX")
            upside = {
                'V': 'Λ', 'I': 'I', 'R': 'Я', 'T': '⊥', 'E': 'Ǝ', 'X': 'X'
            }
            result = ''.join(upside.get(c, c) for c in text)
            mode_name = "Upside Down"
            
        # 021-030: ARABIC & SPECIAL
        elif mode == '021':
            text = kwargs.get('text', "VIRTEX")
            result = ""
            for char in text:
                result += char
                result += random.choice(self.unicode.ARABIC)
            mode_name = "Arabic Mix"
            
        elif mode == '022':
            length = kwargs.get('length', 100)
            result = ''.join(random.choice(self.unicode.ARABIC) for _ in range(length))
            mode_name = "Persian/Urdu"
            
        elif mode == '023':
            text = kwargs.get('text', "VIRTEX")
            result = ""
            for char in text:
                result += char
                result += random.choice(self.unicode.ARABIC)
                result += random.choice(self.unicode.ZERO_WIDTH)
            mode_name = "Arabic + Invisible"
            
        elif mode == '024':
            text = kwargs.get('text', "VIRTEX")
            result = ""
            for char in text:
                result += char
                result += random.choice(self.unicode.ARABIC)
                for _ in range(3):
                    result += random.choice(self.unicode.ZALGO)
            mode_name = "Arabic + Zalgo"
            
        elif mode == '025':
            length = kwargs.get('length', 100)
            result = ''.join(random.choice(self.unicode.SPECIAL) for _ in range(length))
            mode_name = "Special Characters"
            
        elif mode == '026':
            length = kwargs.get('length', 100)
            result = ''.join(random.choice(self.unicode.RUNES) for _ in range(length))
            mode_name = "Ogham Runes"
            
        elif mode == '027':
            length = kwargs.get('length', 100)
            result = ''.join(random.choice(self.unicode.CUNEIFORM) for _ in range(length))
            mode_name = "Linear B"
            
        elif mode == '028':
            length = kwargs.get('length', 100)
            result = ''.join(random.choice(self.unicode.HIEROGLYPHS) for _ in range(length))
            mode_name = "Ugaritic"
            
        elif mode == '029':
            length = kwargs.get('length', 100)
            result = ''.join(random.choice(self.unicode.CUNEIFORM) for _ in range(length))
            mode_name = "Phoenician"
            
        elif mode == '030':
            length = kwargs.get('length', 100)
            result = ''.join(random.choice(self.unicode.SPECIAL) for _ in range(length))
            mode_name = "Osmanya"
            
        # 031-040: EMOJI & SYMBOLS
        elif mode == '031':
            count = kwargs.get('count', 50)
            result = ' '.join(random.choice(self.unicode.EMOJI_COMBOS) for _ in range(count))
            mode_name = "Emoji Combos"
            
        elif mode == '032':
            count = kwargs.get('count', 200)
            result = ''.join(random.choice(self.unicode.EMOJI_COMBOS) for _ in range(count))
            mode_name = "Emoji Flood"
            
        elif mode == '033':
            length = kwargs.get('length', 200)
            result = ''.join(random.choice(self.unicode.MATH) for _ in range(length))
            mode_name = "Math Symbols"
            
        elif mode == '034':
            length = kwargs.get('length', 200)
            result = ''.join(random.choice(self.unicode.BOX) for _ in range(length))
            mode_name = "Box Drawing"
            
        elif mode == '035':
            length = kwargs.get('length', 200)
            result = ''.join(random.choice(self.unicode.BLOCKS) for _ in range(length))
            mode_name = "Block Elements"
            
        elif mode == '036':
            length = kwargs.get('length', 200)
            result = ''.join(random.choice(self.unicode.BRAILLE) for _ in range(length))
            mode_name = "Braille"
            
        elif mode == '037':
            length = kwargs.get('length', 100)
            result = ''.join(random.choice(self.unicode.RUNES) for _ in range(length))
            mode_name = "Runes"
            
        elif mode == '038':
            length = kwargs.get('length', 100)
            result = ''.join(random.choice(self.unicode.CUNEIFORM) for _ in range(length))
            mode_name = "Cuneiform"
            
        elif mode == '039':
            length = kwargs.get('length', 100)
            result = ''.join(random.choice(self.unicode.HIEROGLYPHS) for _ in range(length))
            mode_name = "Hieroglyphs"
            
        elif mode == '040':
            length = kwargs.get('length', 100)
            result = ''.join(random.choice(self.unicode.MUSIC) for _ in range(length))
            mode_name = "Musical Symbols"
            
        # 041-050: ADVANCED & MIXED
        elif mode == '041':
            text = kwargs.get('text', "VIRTEX")
            result = ""
            for char in text:
                result += char
                result += random.choice(self.unicode.ZERO_WIDTH)
                result += random.choice(self.unicode.ARABIC)
                result += random.choice(self.unicode.DIRECTIONAL)
            mode_name = "Mixed Mode Light"
            
        elif mode == '042':
            text = kwargs.get('text', "VIRTEX")
            result = ""
            for char in text:
                result += char
                result += random.choice(self.unicode.ZERO_WIDTH)
                result += random.choice(self.unicode.ARABIC)
                result += random.choice(self.unicode.DIRECTIONAL)
                for _ in range(2):
                    result += random.choice(self.unicode.ZALGO)
            mode_name = "Mixed Mode Medium"
            
        elif mode == '043':
            text = kwargs.get('text', "VIRTEX")
            result = ""
            for char in text:
                result += char
                result += random.choice(self.unicode.ZERO_WIDTH)
                result += random.choice(self.unicode.ARABIC)
                result += random.choice(self.unicode.DIRECTIONAL)
                result += random.choice(self.unicode.SPECIAL)
                for _ in range(3):
                    result += random.choice(self.unicode.ZALGO)
            mode_name = "Mixed Mode Heavy"
            
        elif mode == '044':
            text = kwargs.get('text', "VIRTEX")
            all_chars = self.unicode.get_all()
            result = ""
            for char in text:
                result += char
                for _ in range(5):
                    result += random.choice(all_chars)
            mode_name = "Nuclear Mode"
            
        elif mode == '045':
            text = kwargs.get('text', "VIRTEX")
            intensity = kwargs.get('intensity', 10)
            all_chars = self.unicode.get_all()
            result = "🔥" * 20 + "\n"
            result += "SUPER VIRTEX MAX\n"
            result += "🔥" * 20 + "\n\n"
            
            for _ in range(intensity):
                for char in text:
                    result += char
                    for _ in range(10):
                        result += random.choice(all_chars)
                result += "\n"
                
            result += "\n" + "💀" * 20
            mode_name = "Super Virtex MAX"
            
        elif mode == '046':
            intensity = kwargs.get('intensity', 100)
            all_chars = self.unicode.get_all()
            result = ""
            for i in range(intensity):
                result += f"Loop {i+1}: "
                for _ in range(10):
                    result += random.choice(all_chars)
                result += "\n"
            mode_name = "Infinite Loop"
            
        elif mode == '047':
            length = kwargs.get('length', 500)
            all_chars = self.unicode.get_all()
            result = ''.join(random.choice(all_chars) for _ in range(length))
            mode_name = "Random Generator"
            
        elif mode == '048':
            length = kwargs.get('length', 200)
            pattern = "█" * 10 + "░" * 10 + "▒" * 10 + "▓" * 10
            result = pattern * (length // 40 + 1)
            mode_name = "Pattern Generator"
            
        elif mode == '049':
            length = kwargs.get('length', 200)
            result = ""
            for i in range(length):
                if i % 20 < 10:
                    result += "█"
                else:
                    result += "░"
            mode_name = "Wave Pattern"
            
        elif mode == '050':
            length = kwargs.get('length', 200)
            result = ""
            for i in range(length):
                angle = i * 0.1
                if int(angle) % 2 == 0:
                    result += "█"
                else:
                    result += "░"
            mode_name = "Spiral Pattern"
            
        # 051-060: UTILITY & TOOLS
        elif mode == '051':
            text = input(f"{Y}Enter custom text: {RS}").strip()
            if not text:
                text = "VIRTEX"
            intensity = int(input(f"{Y}Intensity 1-10 (default 5): {RS}").strip() or '5')
            result = ""
            for char in text:
                result += char
                for _ in range(intensity):
                    result += random.choice(self.unicode.get_all())
            mode_name = "Custom Text Virtex"
            
        elif mode == '052':
            length = int(input(f"{Y}Length (default 1000): {RS}").strip() or '1000')
            result = ''.join(random.choice(self.unicode.get_all()) for _ in range(length))
            mode_name = f"Length Generator ({length} chars)"
            
        elif mode == '053':
            iterations = int(input(f"{Y}Iterations (default 50): {RS}").strip() or '50')
            all_chars = self.unicode.get_all()
            result = ""
            for i in range(iterations):
                for _ in range(100):
                    result += random.choice(all_chars)
                result += "\n"
            mode_name = "Crash Test"
            
        elif mode == '054':
            size = int(input(f"{Y}Size (default 1000): {RS}").strip() or '1000')
            all_chars = self.unicode.get_all()
            result = ''.join(random.choice(all_chars) for _ in range(size))
            mode_name = "Unicode Stress"
            
        elif mode == '055':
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
            return None
            
        elif mode == '056':
            text = self.load_from_file()
            if text:
                result = text
                mode_name = "Loaded from file"
            else:
                print(f"{R}[✗] Load failed{RS}")
                input(f"{Y}Press Enter...{RS}")
                return None
                
        elif mode == '057':
            if self.history:
                last = self.history[-1]
                result = self.encrypt_text(last['text'])
                mode_name = "Encrypted"
            else:
                print(f"{Y}[!] No text to encrypt{RS}")
                input(f"{Y}Press Enter...{RS}")
                return None
                
        elif mode == '058':
            text = input(f"{Y}Enter encrypted text: {RS}").strip()
            if text:
                result = self.decrypt_text(text)
                mode_name = "Decrypted"
            else:
                return None
                
        elif mode == '059':
            self.show_history()
            return None
            
        elif mode == '060':
            self.show_favorites()
            return None
            
        # 061-070: DECORATIVE
        elif mode == '061':
            length = kwargs.get('length', 100)
            result = ''.join(random.choice(self.unicode.CURRENCY) for _ in range(length))
            mode_name = "Currency Symbols"
            
        elif mode == '062':
            length = kwargs.get('length', 100)
            result = ''.join(random.choice(self.unicode.ARROWS) for _ in range(length))
            mode_name = "Arrows"
            
        elif mode == '063':
            length = kwargs.get('length', 100)
            result = ''.join(random.choice(self.unicode.DINGBATS) for _ in range(length))
            mode_name = "Dingbats"
            
        elif mode == '064':
            length = kwargs.get('length', 100)
            result = ''.join(random.choice(self.unicode.BLOCKS) for _ in range(length))
            mode_name = "Geometric Shapes"
            
        elif mode == '065':
            length = kwargs.get('length', 100)
            result = ''.join(random.choice(self.unicode.MATH) for _ in range(length))
            mode_name = "Technical Symbols"
            
        elif mode == '066':
            length = kwargs.get('length', 100)
            result = ''.join(random.choice(self.unicode.DINGBATS) for _ in range(length))
            mode_name = "Letterlike Symbols"
            
        elif mode == '067':
            length = kwargs.get('length', 100)
            result = ''.join(str(random.randint(0,9)) for _ in range(length))
            mode_name = "Number Forms"
            
        elif mode == '068':
            length = kwargs.get('length', 100)
            result = ''.join(f"({random.randint(0,9)})" for _ in range(length//3))
            mode_name = "Enclosed Alphanumeric"
            
        elif mode == '069':
            length = kwargs.get('length', 100)
            result = ''.join('㊉㊊㊋㊌㊍㊎㊏' for _ in range(length//7+1))
            mode_name = "Enclosed CJK"
            
        elif mode == '070':
            length = kwargs.get('length', 100)
            result = ''.join('日月水火木金土' for _ in range(length//7+1))
            mode_name = "Ideographic"
            
        # 071-080: WEIRD & FUN
        elif mode == '071':
            length = kwargs.get('length', 50)
            result = ''.join(random.choice(self.unicode.ZODIAC) for _ in range(length))
            mode_name = "Zodiac Signs"
            
        elif mode == '072':
            length = kwargs.get('length', 50)
            result = ''.join(random.choice(self.unicode.PLANETS) for _ in range(length))
            mode_name = "Planets"
            
        elif mode == '073':
            length = kwargs.get('length', 50)
            result = ''.join(random.choice(self.unicode.WEATHER) for _ in range(length))
            mode_name = "Weather"
            
        elif mode == '074':
            length = kwargs.get('length', 50)
            result = ''.join(random.choice(self.unicode.ASTRO) for _ in range(length))
            mode_name = "Astrological"
            
        elif mode == '075':
            length = kwargs.get('length', 50)
            cards = '♠♡♢♣♤♥♦♧'
            result = ''.join(random.choice(cards) for _ in range(length))
            mode_name = "Playing Cards"
            
        elif mode == '076':
            length = kwargs.get('length', 50)
            chess = '♔♕♖♗♘♙♚♛♜♝♞♟'
            result = ''.join(random.choice(chess) for _ in range(length))
            mode_name = "Chess Symbols"
            
        elif mode == '077':
            length = kwargs.get('length', 50)
            games = '⚀⚁⚂⚃⚄⚅⚄⚃⚂⚁⚀'
            result = ''.join(random.choice(games) for _ in range(length))
            mode_name = "Game Symbols"
            
        elif mode == '078':
            length = kwargs.get('length', 50)
            transport = '✈🚂🚆🚇🚈🚉🚊🚝🚞'
            result = ''.join(random.choice(transport) for _ in range(length))
            mode_name = "Transport Symbols"
            
        elif mode == '079':
            length = kwargs.get('length', 50)
            maps = '⬆⬇⬅⬆↖↗↘↙'
            result = ''.join(random.choice(maps) for _ in range(length))
            mode_name = "Map Symbols"
            
        elif mode == '080':
            length = kwargs.get('length', 50)
            alchemy = '🜁🜂🜃🜄🜀🜁🜂🜃'
            result = ''.join(random.choice(alchemy) for _ in range(length))
            mode_name = "Alchemical Symbols"
            
        else:
            return None, None
            
        return result, mode_name
        
    def run(self):
        while True:
            self.print_menu()
            choice = input(f"\n{Y}Pilih menu [001-080/888/999]: {RS}").strip()
            
            if choice == '999':
                print(f"\n{R}Terima kasih! Jangan lupa jadi orang baik.{RS}")
                break
                
            elif choice == '888':
                self.show_stats()
                continue
                
            elif len(choice) == 3 and choice.isdigit():
                result, mode_name = self.generate(choice)
                
                if result is None:
                    continue
                    
                # Tampilkan hasil
                print(f"\n{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
                print(f"{W}Mode: {G}{mode_name}{RS}")
                print(f"{W}Length: {G}{len(result)} characters{RS}")
                print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
                
                # Preview
                preview = result[:500] + "..." if len(result) > 500 else result
                print(f"{Y}Preview:{RS}\n{preview}")
                
                print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
                
                # Copy to clipboard
                if self.copy_to_clipboard(result):
                    print(f"{G}[✓] Copied to clipboard!{RS}")
                else:
                    print(f"{Y}[!] Gagal copy (manual copy aja){RS}")
                    
                # Add to history
                self.add_to_history(result, mode_name)
                
                # Options
                while True:
                    opt = input(f"\n{Y}[S]ave | [F]avorite | [C]ontinue: {RS}").strip().lower()
                    
                    if opt == 's':
                        filename = self.save_to_file(result, mode_name)
                        if filename:
                            print(f"{G}[✓] Saved to {filename}{RS}")
                        else:
                            print(f"{R}[✗] Save failed{RS}")
                            
                    elif opt == 'f':
                        self.add_to_favorites(result, mode_name)
                        
                    elif opt == 'c':
                        break
                        
            else:
                print(f"{R}[✗] Menu tidak valid{RS}")
                time.sleep(1)

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  MAIN
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

if __name__ == "__main__":
    try:
        app = VirtexNuclear()
        app.run()
    except KeyboardInterrupt:
        print(f"\n{R}Bye! Jangan lupa jadi orang baik.{RS}")
    except Exception as e:
        print(f"{R}Error: {e}{RS}")
